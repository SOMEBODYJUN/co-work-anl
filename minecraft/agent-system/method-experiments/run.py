"""Compile isolated design probes using the workstation's own game classes."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state-dir', type=Path, default=ROOT/'.state/minecraft-workstation')
    parser.add_argument('--probe', type=Path, help='Independent Java trial with main(), in the default package')
    args = parser.parse_args()
    state = args.state_dir.resolve()
    dev = state/'build/moddev'
    javac = sorted((state/'toolchain/tools').glob('jdk-*/bin/javac'))
    engine = dev/'artifacts/neoforge-21.1.269.jar'
    cp = dev/'clientLegacyClasspath.txt'
    if len(javac) != 1 or not engine.exists() or not cp.exists():
        parser.error('Need a prepared 21.1.269 workstation. Run bootstrap, build and prepare a client run.')
    if not args.probe:
        tombs = json.loads((ROOT/'minecraft/design/tombs/catalog.json').read_text(encoding='utf-8'))
        cases = {t['id']:t for t in tombs['tombs']}
        if any((cases[k]['route'], cases[k]['retreat']) != ('SDPMC', 'CMNX') for k in ('F4', 'A4', 'L3')):
            parser.error('Recheck upstream routes before using this comparison.')
        if (cases['F4']['floorY']['M'], cases['F4']['floorY']['N']) != (-52, -29):
            parser.error('Recheck rear hall and gallery heights.')
    probe = args.probe.resolve() if args.probe else HERE/'well/WellTrial.java'
    # Run from an ephemeral directory so classes, logs and NBT stay out of source and saves.
    with tempfile.TemporaryDirectory(dir=state) as tmp:
        classpath = os.pathsep.join([tmp, str(engine), *cp.read_text().splitlines()])
        subprocess.run([str(javac[0]), '-proc:none', '-encoding', 'UTF-8', '-cp', classpath,
                        '-d', tmp, str(HERE/'Reach.java'), str(probe)], cwd=tmp, check=True)
        subprocess.run([str(javac[0].with_name('java')), '-ea', '-cp', classpath,
                        probe.stem], cwd=tmp, check=True)


if __name__ == '__main__':
    main()
