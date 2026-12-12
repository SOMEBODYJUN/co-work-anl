"""Recheck real incremental-cache family isolation without reading heldout text."""
import argparse,datetime,hashlib,json,subprocess,sys
from pathlib import Path
import corpus
STUDY=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--full',required=True,type=Path);p.add_argument('--partial',required=True,type=Path);a=p.parse_args()
    audit=json.loads((STUDY/'logs/tool_user/future_mask_audit.json').read_text());expected=set(audit['mask_full'])
    full=corpus.open_cache(a.full);partial=corpus.open_cache(a.partial)
    seen={x[0] for x in partial.execute("SELECT source_id FROM docs WHERE kind='article'")}
    assert corpus.masked_threads(full,'future')==expected
    assert corpus.masked_threads(partial,'future')==expected
    gap=set(audit['missed_before']);assert gap<=seen
    probes=[]
    for sid in sorted(gap):
        cmd=[sys.executable,str(STUDY/'tools/corpus.py'),'--db',str(a.partial),'thread',sid,'--mask','future']
        r=subprocess.run(cmd,capture_output=True,text=True)
        assert r.returncode==2 and 'masked thread' in r.stderr, 'masked source unexpectedly accessible; stdout discarded'
        probes.append({'source_id':sid,'exit_code':r.returncode,'result':'masked thread; no body displayed'})
    args=argparse.Namespace(db=a.partial,mask='future',seed=None,terms=['导师'],kind='both',scope='both',any=False,channel='literal',distinct_threads=False,limit=50,offset=0,origin='mask-regression',parent=None)
    hits=corpus.query(partial,args)['hits'];assert not {h['thread_id'] for h in hits}&expected
    result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fix':'Derive family closure from frozen full source universe, independent of current cache membership','corpus_code_sha256':hashlib.sha256((STUDY/'tools/corpus.py').read_bytes()).hexdigest(),'frozen_source_hashes':corpus.INPUTS,'full_future_families':len(expected),'partial_articles':len(seen),'protected_present':len(expected&seen),'original_missed_ids':sorted(gap),'remaining_missed_ids':sorted((expected&seen)-corpus.masked_threads(partial,'future')),'rejected_thread_probes':probes,'literal_returned_ids_checked':len(hits),'masked_ids_returned':[],'scope':'Real cache identity/ID filtering and rejection paths; no heldout bodies read and no semantic retrieval evaluation'}
    out=STUDY/'outputs/tools/mask_regression_v2.json';out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    full.close();partial.close();print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
