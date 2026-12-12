"""Rebuild the two batches outside the repo; verify the recorded v5 and v3 pages. No rewriting research."""
from follow import L, O, R, v3, sha, stamp
import json, sys, contextlib, io, time
from audit import summary, load

def replay(destination):
    destination.mkdir(exist_ok=False)
    v3.L=destination
    v3.DELTA=destination/'delta.sqlite'
    start=time.perf_counter()
    totals={}
    prior=L.parent/'autonomous_connections_v3'
    for stage in ('old','update','full'):
        if stage!='full':
            v3.build(stage)
            for key in ('threads','sources','hidden_threads_in_batch','hidden_sources_in_batch','counts'):
                assert load(destination/(stage+'.json'))[key]==load(L/(stage+'.json'))[key]
        for log,specs in [(L,['plan.lock.json','repair.lock.json']),(prior,[None,'follow.lock.json'])]:
            v3.O=O.parent/log.name
            for spec in specs:
                # Discard masked previews; the query logs retain offsets and hashes.
                with contextlib.redirect_stdout(io.StringIO()):
                    v3.queries(stage,spec)
                suffix='_'+spec.split('.')[0] if spec else ''
                name=stage+suffix+'_hits.json'
                actual=load(destination/name)
                frozen=load(log/name)
                assert set(actual)==set(frozen)
                field='equal_update_page_and_counts' if stage=='full' else 'result'
                for key in actual:
                    assert actual[key][field]==frozen[key][field], (name,key)
                totals[name]=len(actual)
    assert summary()==load(L/'audit.json')
    for path,digest in load(O/'decision.lock.json')['antecedents'].items():
        assert sha(R/path)==digest,path
    return dict(replay_start=started,end=stamp(),seconds=time.perf_counter()-start,
        execution='v3 arrival.py reused, isolated replay cache, prebuilt full DB, fresh old and incremental DB. Old and update result dicts equal to published versions, full checked by v3.queries against fresh update, all masks future. Rechecked read logs and spans via audit.py. No rerating or new reads.',
        query_counts=totals,queries=sum(totals.values()),decision_sha=sha(O/'decision.lock.json'))

if __name__=='__main__':
    started=stamp()
    target=v3.ALL.parent/'replay'
    result=replay(target)
    v3.write(target/'verification.json',result)
    print(json.dumps(result,indent=2))
