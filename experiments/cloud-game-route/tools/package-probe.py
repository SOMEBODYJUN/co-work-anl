"""Package the tested, closed world as a fresh-instance technical .mrpack.

Run after a clean Minecraft exit. Third-party jars are referenced by their
publisher download URLs and hashes; they are never copied into this archive.
This is a small verification fixture, not the proposed finished personal world.
"""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("probe_root", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
root = args.probe_root.resolve()
files = []
lock_path = Path(__file__).resolve().parents[1] / "evidence/mods-lock.json"
locked = {entry["project"]: entry for entry in json.loads(lock_path.read_text())} if lock_path.exists() else {}
for slug in ("macaws-furniture", "modernfix", "ferrite-core"):
    if slug in locked:
        file = locked[slug]["file"]
    else:
        data = json.loads((root / "evidence" / ("mod-" + slug + ".json")).read_text())
        file = next(f for f in data["selected"]["files"] if f["primary"])
    local = root / "mc-probe/run/mods" / file["filename"]
    for algorithm in ("sha1", "sha512"):
        assert hashlib.new(algorithm, local.read_bytes()).hexdigest() == file["hashes"][algorithm]
    files.append({"path": "mods/" + file["filename"], "hashes": file["hashes"],
                  "env": {"client": "required", "server": "required"},
                  "downloads": [file["url"]], "fileSize": file["size"]})
index = {"formatVersion": 1, "game": "minecraft", "versionId": "cloud-probe-1",
         "name": "Pineapple Cloud Technical Probe", "summary": "Small tested house, furniture and vanilla wolf fixture. Not the final game world.",
         "files": files, "dependencies": {"minecraft": "1.21.1", "neoforge": "21.1.269"}}
world = root / "mc-probe/run/saves/Pineapple Cloud Probe"
assert world.is_dir()
jar = root / "mc-probe/build/libs/examplemod-1.0.0.jar"
assert jar.is_file()
args.output.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("modrinth.index.json", json.dumps(index, indent=2) + "\n")
    for source, target in [(world, "overrides/saves/Pineapple Cloud Probe"),
                           (root / "mc-probe/run/resourcepacks/PineappleProbe", "overrides/resourcepacks/PineappleProbe")]:
        for path in sorted(source.rglob("*")):
            if path.is_file() and path.name != "session.lock":
                z.write(path, target + "/" + path.relative_to(source).as_posix())
    z.write(jar, "overrides/mods/" + jar.name)
    z.write(root / "mc-probe/TEMPLATE_LICENSE.txt", "overrides/PINEAPPLE_TEMPLATE_LICENSE.txt")
    z.writestr("overrides/PINEAPPLE_README.txt", "Technical verification fixture only. Import into a NEW instance. Never overwrite a personal saved world with this template.\nThird-party mods: Macaw's Furniture https://modrinth.com/mod/macaws-furniture ; ModernFix https://modrinth.com/mod/modernfix ; FerriteCore https://modrinth.com/mod/ferrite-core .\nTemplate source: NeoForgeMDKs/MDK-1.21.1-ModDevGradle at 90b2b51b593c2dd1f03c6267000d2dd9c1f3cf66 (MIT). Probe source and changes: SOMEBODYJUN/co-work-anl branch work/ai-workstation, experiments/cloud-game-route .\nUse an authorized Minecraft Java account through your normal launcher. No account data is included.\n")
    # Portable preferences only. No development paths, account IDs or proxy.
    z.writestr("overrides/options.txt", 'version:3955\nrenderDistance:6\nsimulationDistance:5\nmaxFps:60\nguiScale:2\nresourcePacks:["vanilla","file/PineappleProbe"]\nsoundCategory_music:0.0\nsoundCategory_records:0.0\n')
with zipfile.ZipFile(args.output) as z:
    assert z.testzip() is None
    assert all(not n.startswith(("/", "\\")) and ".." not in Path(n).parts for n in z.namelist())
print(json.dumps({"file": args.output.name, "bytes": args.output.stat().st_size,
                  "sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
                  "thirdPartyFiles": len(files), "zipCRC": "passed"}, indent=2))
