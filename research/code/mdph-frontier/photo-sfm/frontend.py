"""Calibrated scene graph from actual image pixels."""
from itertools import combinations
from pathlib import Path
import sys
import cv2 as cv
import numpy as np
from scipy.spatial.transform import Rotation

cv.setNumThreads(1)
cv.setRNGSeed(75)

def load_scene(folder, size):
    images, K, R, C = [], [], [], []
    for path in sorted(Path(folder).glob('*.png')):
        image = cv.imread(str(path))
        if image is None:
            raise ValueError(path)
        scale = min(1., size/max(image.shape[:2]))
        reduced = cv.resize(image, None, fx=scale, fy=scale, interpolation=cv.INTER_AREA)
        values = np.fromstring(path.with_name(path.name+'.camera').read_text(), sep=' ')
        k = values[:9].reshape(3,3).copy()
        k[0] *= reduced.shape[1]/image.shape[1]
        k[1] *= reduced.shape[0]/image.shape[0]
        images.append(reduced)
        K.append(k)
        R.append(values[12:21].reshape(3,3))
        C.append(values[21:24])
    return np.array(images), np.array(K), Rotation.from_matrix(R).as_matrix(), np.array(C)

def normalized(points,k):
    return (points-k[:2,2])/np.array([k[0,0],k[1,1]])

def estimate(a,b,focal):
    if len(a)<25:
        return None
    E,inliers = cv.findEssentialMat(a,b,np.eye(3),method=cv.USAC_MAGSAC,prob=.999,
                                     threshold=1.25/focal,maxIters=2000)
    if E is None or E.shape!=(3,3):
        return None
    count,R,t,mask = cv.recoverPose(E,a,b,np.eye(3),mask=inliers.copy())
    selected=mask.ravel()>0
    if count<22 or count<.45*inliers.sum():
        return None
    left=np.c_[a[selected],np.ones(count)]
    right=np.c_[b[selected],np.ones(count)] @ R
    ray_diff=left/np.linalg.norm(left,axis=1,keepdims=True)-right/np.linalg.norm(right,axis=1,keepdims=True)
    parallax=float(np.rad2deg(np.median(np.linalg.norm(ray_diff,axis=1))))
    if parallax<.45:
        return None
    return R.T,t.ravel(),selected,parallax

def main(folder,out,size):
    images,K,_,_=load_scene(folder,size)
    sift=cv.SIFT_create(nfeatures=10000,contrastThreshold=.018)
    features=[sift.detectAndCompute(cv.cvtColor(im,cv.COLOR_BGR2GRAY),None) for im in images]
    xy=[np.array([k.pt for k in keys]) for keys,_ in features]
    desc=[ds for _,ds in features]
    bf=cv.BFMatcher()
    # Disjoint feature correspondences produce the primary and witness estimates.
    rng=np.random.default_rng(748)
    es=[]; rotations=[]; translation=[]; witness=[]; info=[]; links=[]
    for i,j in combinations(range(len(images)),2):
        def match(a,b):
            return {p.queryIdx:(p.trainIdx,p.distance/q.distance) for p,q in
                    bf.knnMatch(a,b,k=2) if p.distance<.80*q.distance}
        forward,reverse=match(desc[i],desc[j]),match(desc[j],desc[i])
        ids=np.array([(x,y) for x,(y,r) in forward.items() if reverse.get(y,(-1,))[0]==x],int)
        if len(ids)<65:
            continue
        a,b=normalized(xy[i][ids[:,0]],K[i]),normalized(xy[j][ids[:,1]],K[j])
        draw=rng.random(len(ids))<.36
        f=np.mean([K[i,0,0],K[j,0,0]])
        p=estimate(a[~draw],b[~draw],f)
        w=estimate(a[draw],b[draw],f)
        if p is None or p[2].sum()<38:continue
        es.append([i,j]);rotations.append(p[0]);translation.append(p[1])
        witness.append(w[0] if w else np.full((3,3),np.nan))
        agree=np.rad2deg(Rotation.from_matrix(p[0]@w[0].T).magnitude()) if w else None
        info.append([p[2].sum(),p[3],w[2].sum() if w else 0,w[3] if w else 0,agree or 0])
        choices=np.flatnonzero(~draw)[p[2]]
        links.extend([(i,j,*ids[k]) for k in choices])
        print(i,j,len(ids),int(p[2].sum()),int(w[2].sum()) if w else 0,'%.2f'%p[3], None if agree is None else round(agree,3),flush=True)
    np.savez_compressed(out,images=images,K=K,edges=np.array(es),Z=np.array(rotations),
                        t=np.array(translation),witness=np.array(witness), info=np.array(info),
                        links=np.array(links),sizes=np.array([len(x) for x in xy]),xy=np.concatenate(xy))
if __name__=='__main__':
    main(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1280)
