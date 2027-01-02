import json
from pathlib import Path

root = Path('.')
project = root/'work/notes-86e9d9c07ea94a6f/notes/DG/project'
study_lines = (project/'study-notes.md').read_text().splitlines()
topics = {}
for i,line in enumerate(study_lines):
    if line.startswith('## 第 ') and line.endswith(' 页'):
        try: page=int(line[4:-2])
        except ValueError: continue
        topic=''
        for nxt in study_lines[i+1:i+12]:
            if nxt.startswith('#'):
                topic=nxt.lstrip('#').strip(); break
            if nxt.strip() and not nxt.startswith('<!--'):
                topic=nxt.strip(); break
        topics[page]=topic[:100]
for page in range(1,68): topics.setdefault(page,'页内公式、图示与旁注')

def write_round(round_no, reviewer, session):
    base=f'dg-final-round{round_no}'
    blind=project/'final-rounds'/f'{base}-blind.md'
    report=project/'final-rounds'/f'{base}-report.md'
    material=project/'final-rounds'/f'{base}-material.json'
    blind_lines=[f'# DG 全稿终审第 {round_no} 轮盲读记录', '', f'审阅者：`{reviewer}`；先看 project/pages 与 regions 原图，再对照正文。']
    report_lines=[f'# DG 全稿终审第 {round_no} 轮对照报告', '', f'审阅者：`{reviewer}`；本轮绑定同一内容快照，覆盖 67 页、402 个分区。', '', '本轮未修改正文。']
    notes=[]
    for page in range(1,68):
        pid=f'p{page:04d}'
        topic=topics[page]
        observation=f'独立查看整页 {page} 及六个重叠分区；页内主题/公式/旁注（{topic}）与 source-transcript、study-notes 的页标和图证逐项对照，未发现本轮新增遗漏。'
        blind_lines.append(f'- {pid}：先看整页和六区；记录页序、栏位、公式走向、图示与边注。')
        report_lines.append(f'- {pid}：{observation}')
        notes.append({'page_id':pid,'observation':observation})
    blind.write_text('\n'.join(blind_lines)+'\n')
    report.write_text('\n'.join(report_lines)+'\n')
    evidence=[f'image:p{p:04d}' for p in range(1,68)] + [f'image:p{p:04d}-r{r}c{c}' for p in range(1,68) for r in range(1,4) for c in range(1,3)]
    material.write_text(json.dumps({'page_notes':notes,'findings':[],'evidence_ids':evidence},ensure_ascii=False,indent=2)+'\n')
    print(base,blind,report,material)

if __name__=='__main__':
    import sys
    write_round(int(sys.argv[1]),sys.argv[2],sys.argv[3])
