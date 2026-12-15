from pathlib import Path
import os,json,hashlib
R,P,B,V,N,O=[Path(os.environ[k]) for k in ('R','P','B','V','N','O')]
files=[N/v for v in ('SHARED_CONTEXT_v4.md','SHARED_CONTEXT_v1.md','BATCH1_SYNTHESIS.md','BATCH2_SYNTHESIS.md','BATCH3_SYNTHESIS.md')]
files.extend(R/v for v in ('AGENTS.md','prompts/CURRENT_DECISIONS.md','research/knowledge_transfer/01_研究认知传承.md','research/knowledge_transfer/02_历轮研究认识与修正.md'))
files.extend(V/'output'/v for v in ('A_B_Review_20261214.md','ROOT_EVIDENCE_NOTES.md'))
files.extend(P/(v+'.md') for v in ('AGENTS','README','HANDOFF','START_WORK','ROADMAP','ACCEPTANCE','FIRST_WORK_ORDERS','DISPATCH','COORDINATION','DESIGN_EVIDENCE','REPLAY','prompts/00_COMMON','prompts/01_WORK_A','prompts/02_WORK_B'))
files.append(P/'TASK_CLAIMS.csv')
def filemeta(path):
    data=path.read_bytes()
    return dict(path=str(path),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),lf_lines=len(data.rstrip(b'\n').split(b'\n')))
def save(name,value): (O/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
    assert len(files)==26
    d=[filemeta(p) for p in files]
    assert d[0]['sha256']=='ddb10ec9960b83a4bf4684f55e5919990084028e862d8f09bd92592607fee9d4'
    save('initial_read.json',d)
    for p in files[-15:]: print(p.name, p.stat().st_size)
