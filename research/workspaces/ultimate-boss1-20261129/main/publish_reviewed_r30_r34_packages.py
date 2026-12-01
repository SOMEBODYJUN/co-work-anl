"""Bind exact nonauthor comparisons and normally register eight complete sources.

This does not write a new mathematical claim or alter any frozen source. It is
intentionally single-use; receipts identify any partially completed operation.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[4]
WORK=ROOT/'research/workspaces/ultimate-boss1-20261129'
RUN='ultimate-boss1-20261129'
LABELS=['i32','i33','i34','a30','a31','b30','b31','b32']


def digest(b):return hashlib.sha256(b).hexdigest()
def ref(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p
    return {'path':str(p.relative_to(ROOT)),'sha256':digest(p.read_bytes())}
def load(p):return json.loads(Path(p).read_text())
def dump(p,d):
    assert not p.exists(),p
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def run(args,stem):
    out=WORK/'records'/f'{stem}.json';err=WORK/'records'/f'{stem}_stderr.txt'
    assert not out.exists() and not err.exists(),stem
    c=subprocess.run([sys.executable,'work.py',*args],cwd=ROOT,capture_output=True)
    out.write_bytes(c.stdout);err.write_bytes(c.stderr)
    assert c.returncode==0,(stem,c.stderr.decode(),c.stdout.decode())
    return json.loads(c.stdout)


def main():
    handoff=WORK/'records/reviewed_r30_r34_publications_freezes.json'
    assert digest(handoff.read_bytes())=='fbfcdf0f7c1567db9a25ac7b6b8bc725997d5f6b5bc1d95c49d92270b11841c4'
    root_out=WORK/'records/eight_publication_comparison_r34_root_output.json'
    root_err=WORK/'records/eight_publication_comparison_r34_root_stderr.txt'
    assert root_out.read_bytes()==(WORK/'informed-b/eight_publication_comparison_r34.json').read_bytes()
    assert root_err.read_bytes()==b''
    report=WORK/'informed-b/review_eight_complete_publications_r34.md'
    assert digest(report.read_bytes())=='5552283cf6b02df3e87a1bae3130c7853d7cf99d65616a7cd9d56b7f93028f49'
    packages=load(handoff)['packages'];assert len(packages)==8
    checked=[]
    for label,p in zip(LABELS,packages,strict=True):
        dec=WORK/'informed-b'/f'publication_comparison_{label}_r34.json';d=load(dec)
        f=load(ROOT/p['freeze_receipt']['path'])
        assert d['freeze_id']==f['freeze_id'] and d['freeze_revision_pin']==p['freeze_receipt']['revision_pin']
        assert d['independent'] and d['verdict']=='approve'
        assert d['reviewer_agent_id']=='/root/mkc_joint_theta_descent_and_eight_publications_r34'
        assert d['reviewer_agent_id'] not in f['authors']
        assert d['report_ref']==ref(report) and d['reviewed_content_refs']==f['content_refs']
        for r in f['content_refs']:assert digest((ROOT/r['path']).read_bytes())==r['sha256'],r
        checked.append({'key':p['key'],'declaration_ref':ref(dec),'freeze_ref':p['freeze_receipt']})
    dump(WORK/'records/eight_publications_r34_root_comparison_verification.json',{
        'handoff_ref':ref(handoff),'report_ref':ref(report),
        'checker_ref':ref(WORK/'informed-b/eight_publication_comparison_r34.py'),
        'author_output_ref':ref(WORK/'informed-b/eight_publication_comparison_r34.json'),
        'root_output_ref':ref(root_out),'root_stderr_ref':ref(root_err),'exit_code':0,'byte_identical':True,
        'root_read_scope':'Complete eight-package report and complete independent identity/ownership/archive checker read. Each exact declaration and ordered frozen refs verified. This binds editorial comparison, retaining named full mathematical bearings.',
        'ordered_ref_occurrences':588,'ordered_bytes':8110557,'recovered_source_bytes':359674,
        'packages':checked,'rounds_added':0})
    before=ref(ROOT/'research/registry.json')
    records=[]
    for label,p in zip(LABELS,packages,strict=True):
        key=p['key'];stem=key+'_publication_v1'
        dec=WORK/'informed-b'/f'publication_comparison_{label}_r34.json';d=load(dec)
        review=run(['research','studio','review',RUN,'--record-file',str(dec.relative_to(ROOT))],stem+'_r34_review_receipt')
        batch=load(ROOT/p['batch']);obj,=batch['objects']
        plan_id='MKC-R34-'+label.upper().replace('_','-')+'-COMPLETE-PUBLICATION-BACKFLOW'
        plan={'plan_id':plan_id,'freeze_id':d['freeze_id'],'review_id':d['review_id'],
              'claim_scope':'local-result',
              'scope_argument':obj['model']+' '+obj['quantifiers']+' '+obj['scope']+' The complete original source retains its named full bearing and this publication has an exact distinct-editor comparison. All original restrictions and unresolved conditions remain. This context-only result leaves full MKC-ULTIMATE OPEN.',
              'registration_batch_ref':ref(ROOT/p['batch']),
              'object_ids':[obj['object_id']],'edge_refs':[ref(ROOT/p['edge'])],
              'candidate_registry_path':f'research/workspaces/{RUN}/backflow/{plan_id}/proposed.json'}
        plan_path=WORK/'records'/f'{stem}_backflow.json';dump(plan_path,plan)
        promoted=run(['research','studio','promote',RUN,'--record-file',str(plan_path.relative_to(ROOT))],stem+'_promote_receipt')
        registered=run(['research','register','--record-file',promoted['candidate_registry_ref']['path']],stem+'_register_receipt')
        edge=run(['research','edge-check',p['edge']],stem+'_edge_check_receipt')
        records.append({'key':key,'object_id':obj['object_id'],'review':review,'promote':promoted,'register':registered,'edge_check':edge})
        print(json.dumps({'registered':key,'review_plan':promoted['path']}),flush=True)
    check=run(['research','check'],'reviewed_r30_r34_eight_publications_check_receipt')
    build=run(['research','build'],'reviewed_r30_r34_eight_publications_build_receipt')
    result={'status':'eight-complete-publications-registered-and-checked-local-not-yet-pushed',
            'registry_before':before,'registry_after':ref(ROOT/'research/registry.json'),
            'packages':records,'check':check,'build':build,'rounds_added':0,'parent_status':'OPEN'}
    path=WORK/'records/reviewed_r30_r34_eight_publications_registration.json';dump(path,result)
    ledger=WORK/'main/execution_ledger.json';d=load(ledger)
    d['latest_local_publications']['r34_eight_pending_push']={
        'registration_receipt':str(path.relative_to(ROOT)),
        'object_ids':[r['object_id'] for r in records],
        'review_plans':[r['promote']['path'] for r in records],
        'status':result['status']}
    ledger.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'registry_after':result['registry_after'],'check':check,'build':build},ensure_ascii=False),flush=True)


if __name__=='__main__':main()
