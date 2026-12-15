"""Build a dedicated fallback cache for corpus.py --channel near only.
This uses the upstream project code as shipped and the shard-only approach of
retrieval/replay.py. Its output cannot serve --channel union / sorted / blocking.
Use a fresh cache to avoid collisions with any full enrich run.
"""
from pathlib import Path
from contextlib import closing
import json,sys
tools=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(tools))
import corpus,corpus_extra as extra
path=Path(sys.argv[2]).resolve()
dest=extra.directory(path)
if path.exists() or dest.exists():
 raise SystemExit("Please give a NEW path for the near-only cache.")
build=corpus.build(path)
with closing(corpus.open_cache(path)) as db:
 dest.mkdir()
 part=extra.shard(db,dest)
 config={'config':extra.CONFIG,'signature':extra.signature(db),'shards':[part],'scope':'near_only'}
 (dest/'manifest.json').write_text(json.dumps(config)+'\n')
 print(json.dumps({'build':build,'manifest':config},indent=2))
