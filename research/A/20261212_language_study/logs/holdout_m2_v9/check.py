"""Recheck this five-item batch from the study root. Display new verification only."""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

def read(path):
    return json.loads(Path(path).read_text())

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def interval(end, start):
    return (datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()

def audit():
    ids = [m['source_id'] for m in read('protocol/materials.json')['materials'] if m['phase']=='holdout']
    assert len(set(ids))==len(ids)==24
    freeze = read('protocol/HOLDOUT_FREEZE_v3.json')['holdout_input_file_hashes']
    rows = []
    root = Path('logs/holdout_m2_v9')
    for n,sid in enumerate(ids[19:],20):
        lock = read(root/(sid+'.lock.json'))
        out = Path(lock['path'])
        assert out==Path('outputs/m2')/(sid+'.json') and sha(out)==lock['sha256']
        assert len(out.read_text())==lock['artifact_chars']
        report = read(out)
        data = Path('inputs')/(sid+'.json')
        assert sha(data)==report['input_sha256']==freeze[sid]
        src = read(data)
        docs = {d['source_id']:d for d in [src['article'],*src['comments']]}
        assert report['source_id']==sid and report['read_sources']==list(docs)
        assert report['source_sha']==docs[sid]['sha'] and not report['queries_executed']
        refs = report['input_first_refs']
        assert set(refs)=={'primary','independent'}
        for role,ref in refs.items():
            path = Path(ref['path'])
            assert path==Path('outputs')/role/(sid+'.first.json') and ref['sha256']==sha(path)
            assert len(path.read_text())==ref['chars'] and read(path)['source_id']==sid
            assert ref['lock']
            for log in ref['lock']:
                records = [read(log)] if log.endswith('.json') else map(json.loads,Path(log).read_text().splitlines())
                assert any(r.get('path')==str(path) and r['sha256']==sha(path) for r in records)
        quotes = 0
        for j,c in enumerate(report['claims'],1):
            assert c['id']=='F'+str(j) and c['evidence']
            for e in c['evidence']:
                a,b=e['start'],e['end']
                assert 0<=a<b and docs[e['source_id']][e['field']][a:b]==e['quote']
                quotes+=1
        assert lock['quotes']==quotes and lock['claims']==len(report['claims'])
        cost = report['cost']
        assert cost['article_chars']==len(src['article']['text'])
        assert cost['comments']==len(src['comments'])==0 and cost['comment_chars']==0
        initial,second=cost['reads']
        assert set(initial['chars'])=={'P','I','raw'} and second['chars']=={'raw':initial['chars']['raw']}
        assert cost['displayed_chars']==sum(initial['chars'].values())+second['chars']['raw']
        assert initial['start']==cost['started_utc'] and interval(second['start'],initial['start'])>0
        start=cost['started_utc']
        stop=cost['completed_utc']
        assert interval(stop,second['start'])>0 and interval(lock['recorded_utc'],stop)>=0
        rows.append(dict(position=n,source_id=sid,start_utc=start,second_raw_utc=second['start'],
                         end_utc=stop,locked_utc=lock['recorded_utc'],preview_command=f'python3 logs/holdout_m2_v9/channel.py save {n} --preview < manual draft',
                         counts=dict(interval_seconds=interval(stop,start),
                                     article_chars=cost['article_chars'],comments=cost['comments'],comment_chars=cost['comment_chars'],
                                     primary_display_chars=initial['chars']['P'],independent_display_chars=initial['chars']['I'],
                                     raw_display_chars_both_passes=2*second['chars']['raw'],input_display_chars=cost['displayed_chars'],
                                     output_chars=lock['artifact_chars'],claims=lock['claims'],evidence_occurrences=quotes,
                                     questions=len(report['questions']),fusion_decisions=len(report['fusion_decisions']))))
    sums=Counter()
    for row in rows:
        sums.update(row['counts'])
    sums['interval_seconds']=round(sums['interval_seconds'],6)
    return dict(agent='/root/holdout_m2_v9',base_commit='d6b7e83f17da2c41d3325764f342d3563bd4d438',
                checked_utc=datetime.now(timezone.utc).isoformat(),verification_command='python3 logs/holdout_m2_v9/check.py',
                verified_first_locks=2*len(rows),verified_m2_locks=len(rows),rows=rows,totals=dict(sums),
                span_first_display_to_final_lock_seconds=interval(rows[-1]['locked_utc'],rows[0]['start_utc']),
                channel_invocations=dict(show_both_and_raw=5,show_raw_again=5,preview_own_draft=5,save=5),
                tokens=None,price=None,
                accounting='Intervals run from initial show through checks before save. Counts cover input displays as logged by show and locked output files. Draft previews, setup, protocol reading, validation, and status output excluded from character totals. CPU, token, and billing information unavailable. Evidence occurrences include repeated use of the same source.')
if __name__=='__main__':
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
