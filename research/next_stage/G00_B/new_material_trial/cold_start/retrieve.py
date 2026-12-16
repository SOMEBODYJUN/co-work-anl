"""Only IDs from earlier reports reach the exclusion list. No inherited scoring labels."""
from pathlib import Path
import re
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / 'research/next_stage/B03'))
from leads import docs, family, ids

BASE = 'aaa6f9059ad1adbbadd4af9f49547b1bc96ebbf0'
EXCLUDE = ['B03/*.psv', 'B03/*.md', 'G00_B/*.psv', 'G00_B/*.md',
           'A02/same_work_followup/*.md', 'A02/same_work_followup/relation_decisions.jsonl']
WORDS = [r'论文|文章|paper|一作|文章|小论文', r'项目|课题|大创|科研经历|科研项目|课设|毕设|科创',
         r'竞赛|比赛|美赛|国赛|数学建模|数模|电赛|互联网\+|挑战杯', r'作品|作业|设计作品|作品集',
         r'专利|软著|实习经历|实习项目|调研报告|研究报告']
ORAL = r'面试|面经|导师面|面谈|交流|复试|私面|院面|组面|老师面|答辩|汇报|交流会'
ASK = r'提问|问了|问过|问我|被问|问到|问的|拷打|深挖|追问|拷问|讲讲|说说|介绍一下|介绍下|能否介绍|让.{0,4}介绍|谈谈|盘问'
SEASON = r'保研|推免|夏令营|优营|入营|预推|九推|导师|研究生|学硕|直博|专硕'
NOTICE = r'提前|通知|准备好|需要准备|邮件|要求.{0,12}(?:准备|介绍|ppt|展示|汇报)|事先'

def candidates():
    old = subprocess.check_output(
        ['git', 'grep', '-hoE', '[A-Z]{2}-[A-F0-9]{10}', BASE, '--',
         *('research/next_stage/' + s for s in EXCLUDE)], cwd=ROOT, text=True).splitlines()
    block = {family(s) for s in set(old) if s in ids}
    with sqlite3.connect((ROOT / 'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as db:
        ai = {s for s, in db.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    found = []
    for s, d in docs.items():
        if d['kind']!='article' or s in ai or family(s) in block:
            continue
        t = d['text']
        if not re.search(SEASON, t+d['title']):
            continue
        oral = len(re.findall(ORAL, t))
        asks = [m.start() for m in re.finditer(ASK, t)]
        notice = len(re.findall(NOTICE, t, re.I))
        if not oral or not asks:
            continue
        counts = []
        for pattern in WORDS:
            starts = [m.start() for m in re.finditer(pattern, t, re.I)]
            # Distinct mentions near oral questions, with 120-char spacing.
            last = -120
            count = 0
            for pos in starts:
                if pos - last >= 120 and any(abs(a-pos)<70 for a in asks):
                    count += 1
                    last = pos
            counts.append(count)
        if any(counts):
            found.append((max(counts), min(2, notice), min(9, oral), len(asks), s, ids[s]['family_in_prior'], len(t), *counts))
    print('excluded_families',len(block),'ranked',len(found))
    return sorted(found, reverse=True)

if __name__ == '__main__':
    for x in candidates():
        print(*x)
