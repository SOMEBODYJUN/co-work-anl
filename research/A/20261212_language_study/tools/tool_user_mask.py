"""Diagnose incremental masks from sets only. Run between split and append."""
import json
from pathlib import Path
import sys

import corpus
from tool_user_run import LOG, OUT, cli, digest, dump, load, now, split

w = Path(sys.argv[1]).resolve()
full = corpus.open_cache(w / 'all.sqlite')
old = corpus.open_cache(w / 'batch.sqlite')
available = {k for (k,) in old.execute("select source_id from docs where kind='article'")}
assert len(available) == 1486 and not (available & split(full))
for k, h in load(LOG / 'install.json')['source_sha256'].items():
    assert digest(LOG.parents[1] / k) == h, k + " changed; run at the logged commit"
m = corpus.masked_threads(full, "future")
a = corpus.masked_threads(old, "future")
gap = (m & available) - a
protected = (a | m) & available
results = []
for sid in sorted(gap):
    # Do not retrieve a raw thread. Only test the wrapper's rejection path.
    try:
        cli(w / 'batch.sqlite', ['thread', sid], m)
    except SystemExit as exc:
        assert exc.code == 2
        results.append(sid)
    else:
        raise RuntimeError("guard failed")
all_ids = {r['thread_id'] for p in OUT.glob('*.old.json') for r in load(p)['threads']}
assert not all_ids & m
d = dict(utc=now(), source_at="3924c6236cb81e674ad3ebf30db026818dfa99f0",
         command='"$P" "$S/tools/tool_user_mask.py" "$W"', hashes=load(LOG/'install.json')['source_sha256'],
         mask_full=sorted(m), full_present=sorted(m & available), local_raw=sorted(a),
         local_present=sorted(a & available), missed_before=sorted(gap),
         missed_after=sorted((m & available) - protected), wrapper_rejected_ids=results,
         ids_in_old_query_results=len(all_ids), masked_ids_returned=sorted(all_ids & m),
         note="本地遮罩从当前库已在场的输入、作者键和同正文关系展开。移走种子或中间文章时，某些同族还在，但扩展依据不全。交集在屏蔽后、分页前排除，验证只读集合和拒绝路径，未打开漏遮正文。")
dump(LOG/'future_mask_audit.json', d)
print(d['missed_before'], d['missed_after'], d['wrapper_rejected_ids'], d['masked_ids_returned'])
