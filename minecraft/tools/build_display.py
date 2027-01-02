#!/usr/bin/env python3
"""Rebuild the Linux x86-64 display bundle without changing the system.

    python3 minecraft/tools/build_display.py --fetch
    python3 minecraft/tools/build_display.py --downloads ./verified-inputs

Only the resulting portable/display tree goes into the release. Build inputs
are extracted into a fresh private sysroot, never into the host or game tree.
"""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

HOST_LIB = Path("/usr/lib/x86_64-linux-gnu")
XORG = "xorg-server-21.1.16"
SOURCE = "https://www.x.org/releases/individual/xserver/" + XORG + ".tar.xz"
SOURCE_SHA256 = "b14a116d2d805debc5b5b2aac505a279e69b217dae2fae2dfcb62400471a9970"
# From Debian trixie main/binary-amd64/Packages. Only xauth, xclip and glxinfo are
# packaged as binaries. Xtrans headers are compiled directly into the server.
DEBIAN = "https://deb.debian.org/debian/pool/main/"
PACKAGES = {
    "b/bison/bison_3.8.2+dfsg-1+b2_amd64.deb": "ce6eb1f7aad18850e32d223a68f54bcbe756d74f138c8ec5460ad9d220f4d335",
    "b/brotli/libbrotli-dev_1.1.0-2+deb13u1_amd64.deb": "e2caf8700d5b786049bec7eeadf57dd2d8dc8523084f957e74e2e6dbba166fee",
    "b/bzip2/libbz2-dev_1.0.8-6_amd64.deb": "b395471bf69087a18a6baa04d68a9d50497b20f8a2602d9729c7069f820bbe6b",
    "f/flex/flex_2.6.4-8.2+b4_amd64.deb": "75f963765232c356d0a2fb70e780dfa9de2425aca036ec60eefb7fc98a2c905b",
    "f/freetype/libfreetype-dev_2.13.3+dfsg-1+deb13u2_amd64.deb": "7cf36283c8920451fe39435e24675bf4a354340c3fd107155af2bdf449f820df",
    "libb/libbsd/libbsd-dev_0.12.2-2_amd64.deb": "6cd56a2ee4f5cb0cb3c97fe92f98fe263d80ba7c27c92e935a433014f1015c1d",
    "libd/libdrm/libdrm-dev_2.4.124-2_amd64.deb": "83b84b1207c4dda3d64ebad7725a7ad237c69c870668db3b01eabad1052f0dcb",
    "libe/libepoxy/libepoxy-dev_1.5.10-2_amd64.deb": "c53e04d0ef7348542b4e94ddc373a3791304e56b4a78cd72c72ec0cc86e40a44",
    "libf/libfontenc/libfontenc-dev_1.1.8-1+b2_amd64.deb": "41af694eafa686879f8c7f64601d69637f0598256298309fab4e2e3e521b6276",
    "libg/libglvnd/libgl-dev_1.7.0-1+b2_amd64.deb": "2c5044a44bc7cd7a196d554ca6ff78ae0358fbb98b7d2cce49176bdc6a816fe4",
    "libg/libglvnd/libglx-dev_1.7.0-1+b2_amd64.deb": "93d456321c07009491b942783db8c57065b616db713ef5f6a0c629ca078c4ea0",
    "libm/libmd/libmd-dev_1.1.0-2+b1_amd64.deb": "94904db4c531e3a7ec42a1ad0be8a2a9a2b6d2ac8c4e3b1c1d24853ea0be49c8",
    "libp/libpciaccess/libpciaccess-dev_0.17-3+b3_amd64.deb": "dfaa687d4ccb943f5b222261a11a1678992bc499abe472d539aa59c4787a0c33",
    "libp/libpng1.6/libpng-dev_1.6.48-1+deb13u6_amd64.deb": "c340b3a68d3e494290db3952293cbb64f01a8ea1ac75ae0ac6980a3418782415",
    "libp/libpthread-stubs/libpthread-stubs0-dev_0.5-1_amd64.deb": "5e7c88649d87d9e54bab252831e61633aa7aee64c968c2a5a85c76f15c8e2cc8",
    "libx/libx11/libx11-dev_1.8.12-1_amd64.deb": "530de60c9c6dadd997ae7d74eca2a41b25e849373a5ad5dcdb619aa05713d6e0",
    "libx/libxau/libxau-dev_1.0.11-1_amd64.deb": "1e29410af794a3d3790aab9fa0c1b0ec9324697502e982fce4dcdd4610ce3e8a",
    "libx/libxcb/libxcb1-dev_1.17.0-2+b1_amd64.deb": "669949f8d5dff76616630d839b9047b76af553c62c376458094bd759f8fdb903",
    "libx/libxdmcp/libxdmcp-dev_1.1.5-1_amd64.deb": "bc845297d20cf63388c6b248d9ee169a3890347cb1c29bcd9f771684bf17b528",
    "libx/libxext/libxext-dev_1.3.4-1+b3_amd64.deb": "e6bd898976d762a6955ec465870e7f12a3b149f4c5b231b0687e293ed5726532",
    "libx/libxfixes/libxfixes-dev_6.0.0-2+b4_amd64.deb": "1070e0721765992c5355a9585f6eae9e0d11437a7d2b4a2c28123e6e5b0c0b2f",
    "libx/libxfont/libxfont-dev_2.0.6-1+deb13u1_amd64.deb": "cef239836034e5ed10ede825115fbb5a5a3353432ace4217e4672768ddc72e25",
    "libx/libxkbfile/libxkbfile-dev_1.1.0-1+b4_amd64.deb": "ac7c7ce69714195291e299bebab9d349f69579be540364a9280e97db6d9ac71d",
    "libx/libxrender/libxrender-dev_0.9.12-1_amd64.deb": "55121741c44e03cbeb03dabb5721ded1341c987f055d7cae991de7431c9edfa6",
    "libx/libxshmfence/libxshmfence-dev_1.3.3-1_amd64.deb": "52a0a738552cd340c6cf237341e708ceecb1a2547307131d214c20de816be423",
    "m/mesa/mesa-common-dev_25.0.7-2+deb13u1_amd64.deb": "c4093979dd1538882de4e6a5d4a042f26e72bcc06b6a0b364a1af3aa195aca88",
    "m/mesa-demos/mesa-utils-bin_9.0.0-2+b2_amd64.deb": "26ab6bf7ff781cb903a6b1b3518a1926a799024289853cc3693ee0dd922e1e13",
    "m/meson/meson_1.7.0-1_all.deb": "e92d04e60e784336883d537755d09b7dcb856809fa318a0931df3898e84ded95",
    "n/ninja-build/ninja-build_1.12.1-1_amd64.deb": "bc172ce9270bd6fcd6d5335a83ff9d3c7ba0d13ec624cfdfa1b5aa06901dc453",
    "p/pixman/libpixman-1-dev_0.44.0-3_amd64.deb": "091478a78864d25257788473a36b9545ae2e0bc3f621bad3c229090b54b67e1e",
    "x/xauth/xauth_1.1.2-1.1_amd64.deb": "14687bc8e3af350738f61e5a872bcdd83725694cb09d448d75077abd6249679a",
    "x/xclip/xclip_0.13-4_amd64.deb": "14203d9a0138996c647d603fcadd79e6765a0a124f606e386215325ac13ece76",
    "x/xorgproto/x11proto-dev_2024.1-1_all.deb": "6a6764500eb8171d3cd6d793c09902974f8ea87bd20c68d9eac5f1eeaf3fc407",
    "x/xtrans/xtrans-dev_1.4.0-1_all.deb": "9ce1af9464faee0c679348dd11cdf63934c12e734a64e0903692b0cb5af38e06",
    "z/zlib/zlib1g-dev_1.3.dfsg+really1.3.1-1+deb13u1_amd64.deb": "88ebb839a7a54c97dceb647e2a2bfa2451d6f440801ceef3d56f654022637eb9",
}
XCLIP_SOURCE = {
    "x/xclip/xclip_0.13-4.dsc": "6d970c1e914410f71e44785beb1b2db4f027b8568e9b4bf8a0a2e8cfa1312569",
    "x/xclip/xclip_0.13.orig.tar.gz": "ca5b8804e3c910a66423a882d79bf3c9450b875ac8528791fb60ec9de667f758",
    "x/xclip/xclip_0.13-4.debian.tar.xz": "c02404d700b21a139931a10de61799951c67c3f22a310b68a0ceaca1d909d261",
}
SOURCE_INDICES = {
    "x/xauth/xauth_1.1.2-1.1.dsc": "042ec790bd830c17bf1fe195d292f4eed29f0e095db1fb4e5156008ddda2ddd1",
    "m/mesa-demos/mesa-demos_9.0.0-2.dsc": "2dfd8c4625aa5b689f529faaeb4e20dafb114ac31db0f2e02e2150cbeb1ed971",
}
OPTIONS = {
    "xorg": "false", "xnest": "false", "xwin": "false", "xquartz": "false",
    "xephyr": "false", "xvfb": "true", "glamor": "false", "glx": "true",
    "dri1": "false", "dri2": "false", "dri3": "false", "secure-rpc": "false",
    "udev": "false", "udev_kms": "false", "systemd_logind": "false",
    "xselinux": "false", "docs": "false", "devel-docs": "false", "ipv6": "false",
    "listen_unix": "false", "listen_local": "false", "listen_tcp": "true",
    "mitshm": "false", "default_font_path": "built-ins",
    "xkb_dir": "/usr/share/X11/xkb", "xkb_bin_dir": "/usr/bin",
    "xkb_output_dir": ".",  # Always launch Xvfb inside a private writable cwd.
}


def acquire(downloads, url, digest, fetch):
    path = downloads / url.rsplit("/", 1)[1]
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == digest:
        return path
    if not fetch:
        raise SystemExit(f"Missing or invalid {path.name}. Use --fetch to retrieve verified inputs.")
    with urllib.request.urlopen(url, timeout=120) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise SystemExit(f"SHA256 mismatch for {path.name}")
    with tempfile.TemporaryDirectory(dir=downloads) as tmp:
        part = Path(tmp) / path.name
        part.write_bytes(data)
        part.replace(path)
    return path


def patch_file(root, name, replacements):
    path = root / name
    before = after = path.read_text()
    for old, new, count in replacements:
        if after.count(old) != count:
            raise SystemExit(f"Unexpected source for {name}")
        after = after.replace(old, new)
    path.write_text(after)
    return "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                        "a/" + name, "b/" + name))


def prepare(root, downloads, fetch):
    archive = acquire(downloads, SOURCE, SOURCE_SHA256, fetch)
    for item, digest in XCLIP_SOURCE.items():
        acquire(downloads, DEBIAN + item, digest, fetch)
    with tarfile.open(archive) as package:
        package.extractall(root, filter="data")
    sysroot = root / "sysroot"
    for item, digest in PACKAGES.items():
        package = acquire(downloads, DEBIAN + item, digest, fetch)
        subprocess.run(["dpkg-deb", "-x", package, sysroot], check=True)
    # The -dev packages supply the linker names but the SONAME targets are
    # already installed in this host image. No host links go into portable/.
    libs = sysroot / HOST_LIB.relative_to("/")
    for link in libs.glob("*.so"):
        if link.is_symlink() and not link.exists():
            target = link.resolve()
            runtime = HOST_LIB / target.name
            if target.is_relative_to(libs) and runtime.exists():
                target.symlink_to(runtime)
    # DISPLAY controls the client address only. Change the actual Xtrans bind
    # address in this isolated copy, and keep the diff with the exact sources.
    changes = patch_file(root, "sysroot/usr/include/X11/Xtrans/Xtranssock.c", [
        ("INADDR_ANY", "INADDR_LOOPBACK", 2), ("in6addr_any", "in6addr_loopback", 1)])
    changes += patch_file(root, XORG + "/include/meson.build", [
        ("dri_dep.get_pkgconfig_variable('dridriverdir')", repr(str(HOST_LIB / "dri")), 1)])
    return changes


def compile_server(root, jobs, log):
    usr = root / "sysroot/usr"
    libs = usr / "lib/x86_64-linux-gnu"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=str(usr / "lib/python3/dist-packages"),
               PATH=str(usr / "bin") + os.pathsep + os.environ["PATH"],
               PKG_CONFIG_PATH=f"{libs}/pkgconfig:{usr}/share/pkgconfig",
               PKG_CONFIG_SYSROOT_DIR=str(usr.parent), TMPDIR=str(root),
               BISON_PKGDATADIR=str(usr / "share/bison"), LIBRARY_PATH=str(libs))
    meson = [sys.executable, "-m", "mesonbuild.mesonmain"]
    commands = [
        [*meson, "setup", "build", XORG, "--buildtype=release", "--prefix=/usr",
         "--wrap-mode=nodownload", *(f"-D{k}={v}" for k, v in OPTIONS.items())],
        ["ninja", "-C", "build", f"-j{jobs}", "hw/vfb/Xvfb"],
        # Meson's installation step removes its private build-time RUNPATH.
        [*meson, "install", "-C", "build", "--destdir", str(root / "stage"),
         "--no-rebuild", "--tags", "runtime"],
    ]
    with log.open("w") as out:
        for args in commands:
            code = subprocess.call(args, env=env, cwd=root, stdout=out, stderr=subprocess.STDOUT)
            if code:
                raise SystemExit(f"Display build failed in {args[0]}. Inspect {log}.")


def bundle(root, downloads, changes):
    dest = root / "display"
    for folder in ["bin", "licenses", "source"]:
        (dest / folder).mkdir(parents=True)
    usr = root / "sysroot/usr"
    executables = {"Xvfb": root / "stage/usr/bin/Xvfb", "xclip": usr / "bin/xclip",
                   "xauth": usr / "bin/xauth", "glxinfo": usr / "bin/glxinfo.x86_64-linux-gnu"}
    for name, source in executables.items():
        target = dest / "bin" / name
        shutil.copyfile(source, target)
        target.chmod(0o755)
        dynamic = subprocess.check_output(["readelf", "-d", target])
        if b"RUNPATH" in dynamic or b"RPATH" in dynamic or os.fsencode(root) in target.read_bytes():
            raise SystemExit(f"{name} still contains build paths")
        links = subprocess.check_output(["ldd", target], env={"PATH": os.defpath})
        if b"not found" in links or os.fsencode(root) in links:
            raise SystemExit(f"{name} has unresolved host libraries")
    shutil.copyfile(root / XORG / "COPYING", dest / "licenses/xorg-server.txt")
    for name in ("xauth", "xclip", "mesa-utils-bin", "xtrans-dev"):
        shutil.copyfile(usr / "share/doc" / name / "copyright", dest / "licenses" / (name + ".txt"))
    shutil.copyfile("/usr/share/common-licenses/GPL-2", dest / "licenses/GPL-2.txt")
    source = dest / "source"
    shutil.copyfile(downloads / (XORG + ".tar.xz"), source / (XORG + ".tar.xz"))
    for item in XCLIP_SOURCE:
        filename = Path(item).name
        shutil.copyfile(downloads / filename, source / filename)
    # Keep the original unmodified Xtrans source next to the Xorg tarball.
    xtrans = next(name for name in PACKAGES if name.startswith("x/xtrans/"))
    shutil.copyfile(downloads / Path(xtrans).name, source / Path(xtrans).name)
    sources = {SOURCE: SOURCE_SHA256}
    sources.update({DEBIAN + k: v for k, v in {**PACKAGES, **XCLIP_SOURCE, **SOURCE_INDICES}.items()})
    (source / "sha256-by-url.json").write_text(json.dumps(sources, indent=2) + "\n")
    (source / "portable.patch").write_text(changes)
    shutil.copyfile(__file__, source / "build_display.py")
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, default=Path(".state/minecraft-display-build"))
    parser.add_argument("--downloads", type=Path, help="Directory with locked Xorg and Debian archives")
    parser.add_argument("--fetch", action="store_true", help="Download missing or invalid build inputs")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    work = args.work.resolve()
    downloads = (args.downloads or work / "downloads").resolve()
    downloads.mkdir(exist_ok=True, parents=True)
    target = work / "portable/display"
    target.parent.mkdir(exist_ok=True, parents=True)
    if target.exists():
        raise SystemExit(f"Output exists. Use an empty --work directory to rebuild: {target}")
    with tempfile.TemporaryDirectory(dir=work) as temp:
        root = Path(temp)
        changes = prepare(root, downloads, args.fetch)
        compile_server(root, args.jobs, work / "build.log")
        bundle(root, downloads, changes).rename(target)
    print(target)


if __name__ == "__main__":
    main()
