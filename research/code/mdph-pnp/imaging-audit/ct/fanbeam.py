"""HTC2022 measured fan-beam data and CPU projector. Angles come from the scan."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
from urllib.request import urlretrieve

import numpy as np
import torch
from scipy.io import loadmat
from scipy.sparse import csr_matrix
from mdph_pnp.operators.base import CGOperator

DIGEST = {
    "teaching": "0b7aa2a252ff63d07a9aa3d9f9af218a57f0da1f4bb8fb5e00e6c6595ce18472",
    "test": "8a19e3ef853a96d21bdf411e4846012218a7258bc5260fc8cf5aa908f395f9bf",
}
# Fixed display scale in attenuation per original (512-grid) pixel.
UNIT = 0.006


def archive(folder, split):
    target = Path(folder) / (split + ".zip")
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_suffix(".part")
        urlretrieve(f"https://zenodo.org/records/8037380/files/htc2022_{split}_data.zip", partial)
        if sha256(partial.read_bytes()).hexdigest() != DIGEST[split]:
            raise ValueError("Wrong HTC2022 archive checksum")
        partial.replace(target)
    if sha256(target.read_bytes()).hexdigest() != DIGEST[split]:
        raise ValueError("Wrong HTC2022 archive checksum")
    return target


def read_scan(path, object_id, views=31, span=90, start=0, official=True):
    """Subsample measured rows only. Test split uses supplied limited-angle sinograms."""
    test = Path(path).stem == "test"
    base = ("htc2022_" if test else "htc2022_teaching_data/htc2022_") + object_id
    with ZipFile(path) as z:
        def data(suffix, key):
            return loadmat(BytesIO(z.read(base+suffix+".mat")), simplify_cells=True)[key]
        if test and official:
            d = data("_limited", "CtDataLimited")
            rows = np.linspace(0, len(d["sinogram"])-1, views).round().astype(int)
        else:
            d = data("_full", "CtDataFull")
            rows = np.linspace(start*2, (start+span)*2, views).round().astype(int)
        p = d["parameters"]
        proj = d["sinogram"][rows]
        t = np.deg2rad(p["angles"][rows])
        dso = float(p["distanceSourceOrigin"] / p["effectivePixelSizePost"])
        ref = "_recon_fbp" if test else "_full_recon_fbp"
        xref = data(ref, "reconFullFbp") / UNIT
        seg = data(ref + "_seg", "reconFullFbpSeg")
    assert proj.shape == (views, 560) and xref.shape == seg.shape == (512, 512)
    assert len(np.unique(rows)) == views
    return t, proj, dso, xref, seg


def block_average(image, factor=4):
    a, b = image.shape
    return image.reshape(a//factor, factor, b//factor, factor).mean((1,3))


class FanBeam(CGOperator):
    """Approximate fan-flat projector, sparse matrix transpose, bounded operator norm.

    Pixel centers are splatted on a linear detector grid. D is the source-to-origin
    distance in binned pixel units. At angle zero the source is below the center.
    For local pixel coordinates (x,v), q=x*D/(D+v) is the detector coordinate
    after correcting magnification. The line-integral Jacobian is
    D/(D+v)*sqrt(1+(q/D)^2). All masks and geometry are independent of xref.
    """
    def __init__(self, t, dso, binning=4, cg_steps=8):
        super().__init__(512//binning, "cpu", cg_steps)
        if 512 % binning or 560 % binning:
            raise ValueError("binning must divide 512 and 560")
        self.binning = binning
        n = self.size
        m = 560//binning
        self.measurement_shape = (len(t), m)
        self.d = d = dso/binning
        yy, xx = np.indices((n,n), dtype=np.float64).reshape(2, -1) - (n-1)/2
        cos, sin = np.cos(t)[:, None], np.sin(t)[:, None]
        x, v = cos*xx - sin*yy, -sin*xx - cos*yy
        q = x*d/(d+v)
        jac = d/(d+v)*np.sqrt(1+(q/d)**2)
        s = q + (m-1)/2
        i = np.floor(s).astype(np.int32)
        r = s-i
        ii = np.arange(len(t),dtype=np.int32)[:,None]*m
        jj = np.broadcast_to(np.arange(n*n,dtype=np.int32),s.shape)
        pieces = []
        for idx, w in ((i,1-r),(i+1,r)):
            ok = (0 <= idx) & (idx < m)
            pieces.append(csr_matrix(((w*jac)[ok], ((ii+idx)[ok],jj[ok])), shape=(len(t)*m,n*n)))
        mat = pieces[0]+pieces[1]
        self.scale = float((mat.sum(0).max()*mat.sum(1).max())**-.5)
        self.a64 = mat*self.scale
        self.a32 = self.a64.astype(np.float32)

    def data(self, proj):
        y = proj.reshape(*self.measurement_shape, self.binning).mean(-1)
        return torch.tensor(y * self.scale / (self.binning*UNIT), dtype=torch.float32)

    def forward(self, x):
        self._check(x)
        a = self.a64 if x.dtype == torch.float64 else self.a32
        return torch.from_numpy(a @ x.detach().numpy().ravel()).reshape(self.measurement_shape)

    def adjoint(self, y):
        self._check(y, observed=True)
        a = self.a64 if y.dtype == torch.float64 else self.a32
        return torch.from_numpy(a.T @ y.detach().numpy().ravel()).reshape(self.image_shape)

    def init(self, y):
        """Hann-ramp initialization with detector cosine weighting, approximate fan FBP."""
        views, m = self.measurement_shape
        q = torch.arange(m, dtype=y.dtype) - (m-1)/2
        weight = torch.rsqrt(1 + (q/self.d)**2)
        f = torch.fft.rfftfreq(m*2, dtype=y.dtype)
        ramp = .5*f*(1 + torch.cos(2*np.pi*f))
        fy = torch.fft.irfft(torch.fft.rfft(y*weight,n=2*m)*ramp,n=2*m)[...,:m]
        return (self.adjoint(fy)*(np.pi/(views*self.scale**2))).clamp(0,1)


class DiscStart(FanBeam):
    """Initialize a homogeneous disc using only the edges of measured profiles.

    No segmentation or full-angle reconstruction is used to estimate the support.
    Later iterations are unrestricted, even outside this initial support.
    """
    def __init__(self, t, dso, binning=4, cg_steps=8):
        super().__init__(t, dso, binning, cg_steps)
        self.basis = np.column_stack([np.cos(t), np.sin(t)])

    def init(self, y):
        p = y.detach().numpy()*(self.binning*UNIT/self.scale)
        edge = p>.12
        if not edge.any(axis=1).all():
            raise ValueError("Missing disc boundary")
        left = edge.argmax(1)
        right = p.shape[1]-1-edge[:,::-1].argmax(1)
        mid = (left+right+1-p.shape[1])/2
        cx,cy = np.linalg.lstsq(self.basis,mid,rcond=None)[0]
        radius = np.median(right-left+1)/2
        row,col = np.indices(self.image_shape) - (self.size-1)/2
        disc = np.clip(radius+.5-np.hypot(col-cx,row+cy),0,1)
        disc = torch.tensor(disc,dtype=y.dtype)
        profile = self.forward(disc)
        intensity = (profile*y).sum()/profile.square().sum()
        return (disc*intensity).clamp(0,1)
