"""Serially install precisely the two independently reviewed archive editions.

All changes use ordinary studio, register and graph gates. Historical frozen
files remain immutable. The full registry candidates stay local in backflow/.
"""
from pathlib import Path
import copy
import hashlib
import json
import subprocess

ROOT=Path(__file__).resolve().parents[4]
BASE=Path('research/workspaces/ultimate-boss1-20261129')
REC=BASE/'records'
RUN='ultimate-boss1-20261129'


def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def ref(path):return {'path':str(path),'sha256':sha(path)}


def read(path):return json.loads((ROOT/path).read_text())


def put(path,data):
    (ROOT/path).parent.mkdir(parents=True,exist_ok=True)
    (ROOT/path).write_text(json.dumps(data,indent=2)+'\n')


def call(args,name):
    result=subprocess.run(['python','work.py','research',*args],cwd=ROOT,capture_output=True,text=True)
    (ROOT/REC/(name+'.json')).write_text(result.stdout)
    (ROOT/REC/(name+'_stderr.txt')).write_text(result.stderr)
    if result.returncode:raise RuntimeError((args,result.returncode,result.stderr[-5000:]))
    return json.loads(result.stdout)


def main():
    checker=BASE/'informed-b/i28_i29_archive_revision_checks_r30.py'
    output=REC/'i28_i29_archive_revision_root_output_r30.json'
    assert (ROOT/output).read_bytes()==(ROOT/BASE/'informed-b/i28_i29_archive_revision_checks_r30.json').read_bytes()
    assert not (ROOT/REC/'i28_i29_archive_revision_root_stderr_r30.txt').read_bytes()
    packages=read(REC/'i28_i29_archive_transport_v2_freezes.json')
    before=read('research/registry.json');before_sha=sha('research/registry.json')
    assert before_sha=='42d58d0e64b7f4e21518b53bf8dc2f280871fb77ae43fa4e0e8d11801c5b75fe'
    results=[]
    for package,label in zip(packages,('i28','i29')):
        key=package['key']
        declaration_path=BASE/'informed-b'/('publication_comparison_'+label+'_archive_rev2_r30.json')
        declaration=read(declaration_path);frozen=read(package['freeze_receipt']['path'])
        assert declaration['reviewed_content_refs']==frozen['content_refs']
        assert declaration['freeze_revision_pin']==package['freeze_receipt']['revision_pin']
        assert declaration['verdict']=='approve' and declaration['reviewer_agent_id'] not in frozen['authors']
        for r in frozen['content_refs']+[declaration['report_ref']]:assert sha(r['path'])==r['sha256']
        review=call(['studio','review',RUN,'--record-file',str(declaration_path)],key+'_archive_v2_review_receipt')
        request=copy.deepcopy(read(REC/(key+'_publication_v1_backflow.json')))
        request['plan_id']='MKC-'+label.upper()+'-ARCHIVE-PUBLICATION-V2-BACKFLOW'
        request['freeze_id']=package['freeze_id'];request['review_id']=declaration['review_id']
        request['registration_batch_ref']=ref(package['batch']);request['edge_refs']=[ref(package['edge'])]
        request['candidate_registry_path']=str(BASE/'backflow'/request['plan_id']/'proposed.json')
        rp=REC/(key+'_publication_archive_v2_backflow_v2.json');put(rp,request)
        plan=call(['studio','promote',RUN,'--record-file',str(rp)],key+'_archive_v2_initial_promote_v2_receipt')
        registered=call(['register','--record-file',plan['candidate_registry_ref']['path']],key+'_archive_v2_initial_register_receipt')
        results.append({'key':key,'review_receipt':review,'request_ref':ref(rp),'initial_plan':plan,'initial_register':registered})
        print('Installed reviewed object edition '+key,flush=True)
    current=read('research/registry.json');current_sha=sha('research/registry.json')
    replacement={p['old_edge']:p['edge'] for p in packages}
    active=[]
    for edge in current['edge_files']:
        value=replacement.get(edge,edge)
        if value not in active:active.append(value)
    expected=[replacement.get(v,v) for v in before['edge_files']]
    assert active==expected and len(active)==len(before['edge_files'])
    proposed=copy.deepcopy(current);proposed['edge_files']=active
    proposed['backflow_guard']={'registry':'research/registry.json','base_sha256':current_sha}
    mp=BASE/'backflow/archive_v2_edge_activation/proposed.json';put(mp,proposed)
    migration={'base_registry_sha256':current_sha,'candidate_ref':ref(mp),
               'exact_replacements':[{'old_ref':ref(p['old_edge']),'new_ref':ref(p['edge']),
                                      'reviewed_manifest_ref':ref(p['transport_manifest'])} for p in packages],
               'old_edge_files_unchanged':True,
               'all_objects_and_materials_unchanged_by_edge_activation':True,
               'active_edge_count_before_and_after':len(active)}
    migration['registration']=call(['register','--record-file',str(mp)],'i28_i29_archive_v2_active_edge_register_receipt')
    put(REC/'i28_i29_archive_v2_active_edge_migration.json',migration)
    for package,row in zip(packages,results):
        key=package['key']
        plan=call(['studio','promote',RUN,'--record-file',row['request_ref']['path']],key+'_archive_v2_final_promote_receipt')
        row['final_plan']=plan
        row['final_register']=call(['register','--record-file',plan['candidate_registry_ref']['path']],key+'_archive_v2_final_register_receipt')
        row['edge_check']=call(['edge-check',package['edge']],key+'_archive_v2_edge_check_receipt')
        print('Final active plan checked '+key,flush=True)
    check=call(['check'],'i28_i29_archive_v2_research_check')
    build=call(['build'],'i28_i29_archive_v2_research_build')
    after=read('research/registry.json')
    oldobjects={o['object_id']:o for o in before['objects']}
    newobjects={o['object_id']:o for o in after['objects']}
    assert oldobjects.keys()==newobjects.keys()
    changed={oid for oid in oldobjects if oldobjects[oid]!=newobjects[oid]}
    expected_ids={read(p['batch'])['objects'][0]['object_id'] for p in packages}
    assert changed==expected_ids
    for oid in changed:
        assert {k for k in oldobjects[oid] if oldobjects[oid][k]!=newobjects[oid][k]}=={'version','evidence'}
    materials={m['path']:m for m in after['materials']}
    for old in before['materials']:
        new=materials[old['path']]
        assert old['sha256']==new['sha256'] and set(old.get('object_ids',[]))<=set(new.get('object_ids',[]))
    assert after['edge_files']==expected
    receipt={'before_registry_sha256':before_sha,'final_registry_ref':ref('research/registry.json'),
             'root_read_full_transport_report_and_checker':True,'exact_root_replay_ref':ref(output),
             'author_checker_ref':ref(checker),'results':results,
             'migration_ref':ref(REC/'i28_i29_archive_v2_active_edge_migration.json'),
             'research_check':check,'research_build':build,'only_two_object_evidence_versions_changed':True,
             'all_prior_material_hashes_and_owners_preserved':True,
             'exactly_two_active_edges_replaced_old_files_preserved':True,
             'registered_locally_not_yet_pushed':True,'parent_status':'OPEN'}
    put(REC/'i28_i29_archive_v2_binding_and_gates.json',receipt)
    print(json.dumps({'check':check,'build':build,'final_registry_sha256':sha('research/registry.json'),
                      'plans':[x['final_plan']['path'] for x in results]},indent=2))


if __name__=='__main__':main()
