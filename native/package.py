"""Build an offline runtime ZIP with dependency notices."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse, json, os, tomllib
here=Path(__file__).resolve().parent
def notices(src, with_cargo=False):
    seen=set()
    def add(dep,version,license,root):
        key=(dep,version)
        if key in seen:return
        seen.add(key)
        yield f"\n----- {dep} {version} [{license}] -----\n"
        for p in sorted(root.iterdir()):
            if p.is_file() and p.name.lower().startswith(('license','licence','copying','notice','copyright','unlicense')):
                yield p.read_text(encoding='utf-8',errors='replace')+'\n'
    for folder,meta in json.loads((src/'package-lock.json').read_text(encoding='utf-8'))['packages'].items():
        if not folder or meta.get('dev') or not (src/folder).is_dir():continue
        yield from add(folder.rsplit('node_modules/',1)[-1],meta['version'],meta.get('license',''),src/folder)
    if with_cargo:
        cargo=Path(os.environ.get('CARGO_HOME',str(Path.home()/'.cargo')))/'registry'/'src'
        for pkg in tomllib.loads((src/'Cargo.lock').read_text(encoding='utf-8'))['package']:
            name,version=pkg['name'],pkg['version']
            folder=next(cargo.glob('*/'+name+'-'+version),None)
            if not folder or not (folder/'Cargo.toml').is_file():continue
            manifest=tomllib.loads((folder/'Cargo.toml').read_text(encoding='utf-8'))['package']
            yield from add('crate '+name,version,manifest.get('license',''),folder)
def pack(root,kind,dest):
    desktop=kind=='hk'
    name='HarnessKit-1.19.0-workstation-win-x64' if desktop else 'Skill-Dock-1.1.1-workstation'
    files=['LICENSE','NOTICE.md'] if desktop else ['LICENSE','NOTICE.md','plugin.json','mcp_config.json','hooks.json','package.json','assets/logo.svg','dist/app.html','dist/server.mjs','scripts/session-check.mjs','scripts/track-workspace.mjs','skills/skill-dock-assistant/SKILL.md']
    dest.mkdir(exist_ok=True,parents=True)
    out=dest/(name+'.zip')
    with ZipFile(out,'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
        for file in files:z.write(root/file,file)
        if desktop:z.write(root/'target/release/hk-desktop.exe','HarnessKit.exe')
        z.writestr('THIRD-PARTY-NOTICES.txt',''.join(notices(root,desktop)))
    with ZipFile(out) as z:
        if z.testzip():raise ValueError('ZIP integrity failure')
        print(name,out.stat().st_size,'bytes')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind',choices=['hk','dock'])
    parser.add_argument('--source',type=Path)
    parser.add_argument('--dest',type=Path,default=here/'out')
    args=parser.parse_args()
    pack(args.source or here/('HarnessKit' if args.kind=='hk' else 'skill-dock'),args.kind,args.dest)
