"""Reproduce background-only candidate displays used before locking six works."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

D = Path(__file__).resolve().parent
P = D.parent
sys.path.insert(0, str(P))
import leads


def shown():
    skip = {leads.family(r['sid']) for p in
            [P/'prior.psv', P/'followup/prior.psv', P/'verification/prior.psv']
            for r in csv.DictReader(p.open(), delimiter='|')}
    skip.update(leads.family(r['sid']) for r in
                csv.DictReader((P/'verification/seen.csv').open()) if r.get('sid'))
    gate_skip = set(skip)
    for path, key in [(leads.I/'base/gates.csv', 'sid'),
                      (leads.I/'base/language.csv', 'source'),
                      (leads.B/'final_joint/results/matrix.csv', 'source_id'),
                      (leads.B/'continuation/gate_contrast_next/results/paths.csv', 'source_id')]:
        gate_skip.update(leads.family(r[key]) for r in csv.DictReader(path.open()) if r.get(key))
    result = []
    for mode in (1, 2, 3):
        found = []
        for row in csv.DictReader((P/'pool/candidates.csv').open()):
            if not int(row['gate_score']) or row['family'] in (gate_skip if mode == 3 else skip):
                continue
            if mode < 3 and (int(row['blocked']) or int(row['prior'])):
                continue
            sid = row['sid']
            text = leads.docs[sid]['text']
            spans = []
            pattern = r'[^。！？\n；]{12,180}' if mode == 1 else r'[^。！？\n；]{8,180}'
            for m in re.finditer(pattern, text[:min(1800, len(text)//2)]):
                s = m.group()
                if not re.search(r'科研|大创|一作|二作|负责|复现|项目|论文|竞赛', s):
                    continue
                if mode > 1 and not re.search(r'我|本人|一篇|一段|一项|科研[：:]|论文[：:]', s):
                    continue
                deny = r'问|面试|答|导师|老师|建议|复盘|总结|考核|复试|怎么|如何|拷打|原理'
                if mode > 1:
                    deny += r'|如果|可以|很多|模板|团队[配供]|保研圈'
                if not re.search(deny, s):
                    spans.append([m.start(), m.end(), s])
            if spans:
                key = hashlib.sha256(('validation-v1-'+sid).encode()).hexdigest()
                found.append((key, dict(mode=mode, sid=sid, family=row['family'],
                                        length=len(text), spans=spans[:2])))
        result.extend(r for _, r in sorted(found)[:{1: 8, 2: 10, 3: 999}[mode]])
    return result


if __name__ == '__main__':
    target = Path(sys.argv[1])
    target.write_text(''.join(json.dumps(r, ensure_ascii=False, sort_keys=True)+'\n' for r in shown()))
