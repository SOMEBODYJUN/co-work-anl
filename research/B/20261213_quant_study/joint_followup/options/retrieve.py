"""Search the frozen corpus for simultaneous or competing opportunities."""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
sys.path.insert(0, str(B / 'portfolios/v3'))
from compare import read_inputs, write, checksum

EXTRA = {
    'semantic/reading_evidence.csv': 'source_id',
    'attendance/source_review.csv': 'source_id',
    'attendance/targeted/source_review.csv': 'source_id',
    'reporting/feedback/choice_observations.csv': 'doc_id',
    'reporting/transfer/source_review.csv': 'doc_id',
    'contact/signals/evidence.csv': 'source_id',
    'contact/lamda/lamda_spans.csv': 'source_id',
    'portfolios/v3/results/spans.csv': 'source_id',
    'contact/signals/screening.psv': 'source_id',
}
PATTERNS = {
    'path': r'保研|推免|预推|夏令营|入营|优营|进营|直博|九推|预录取|复试|候补|递补',
    'capacity': r'名额|指标|候补|递补|鸽|捞|补录|满了|占坑|占位|排队|拒绝',
    'calendar': r'冲突|撞[车期]|撞到|赶不(上|及)|来不及|同时段|二选一|时间重[合叠]|截止|改[签期]|确认时间|同一天|先到先得',
    'decision': r'拒[绝了]|放[弃了]|没去|不去|未去|没[有]?参加|没[有]?去|没[有]?报|取舍|选择了|纠结|最后去|退出|毁约|鸽|答应|承诺|犹豫|签约|最后选|最终选|只选|选择去|推掉|婉拒|退营|放手|没法去',
    'alternative': r'offer|[oO]ff[eE]r|保底|优营|已有|已拿|已经[拿有]|已定|上岸|拟录取|预录取|去向|拿到|好几个|两所|两个|另一个|另一所|另一家|手里|备选',
    'condition': r'方向|培养|联培|校区|意向|导师|学硕|专硕|直博|经费|待遇|学费|奖学金|专业课|机试|笔试|面试|线下|线上|推荐信|签字|盖章|排名|六级',
}
LOOKUP = {k: re.compile(p, re.I) for k, p in PATTERNS.items()}


def corpus():
    docs, ids, fp, prior = read_inputs(ROOT)
    for path, key in EXTRA.items():
        fp[str((B / path).relative_to(ROOT))] = checksum(B / path)
        with (B / path).open(encoding='utf-8-sig', newline='') as f:
            for row in csv.DictReader(f, delimiter='|' if path.endswith('.psv') else ','):
                prior[ids[row[key]]['family']].add(path)
    return docs, ids, fp, prior


def screen(out):
    docs, ids, fp, prior = corpus()
    hits = []
    counts = Counter()
    for s, d in docs.items():
        fam = ids[s]['family']
        k = d['kind']
        m = {t: len(p.findall(d['title'] + '\n' + d['text'])) for t, p in LOOKUP.items()}
        counts[k] += 1
        # Thread membership is only a lead. Authors and commenters remain separate.
        path = m['path'] or (k == 'comment' and LOOKUP['path'].search(
            docs[d['thread_id']]['title'] + '\n' + docs[d['thread_id']]['text']))
        if not path or not (m['decision'] or m['calendar']) or not (
                m['alternative'] or m['capacity'] or m['calendar'] or m['condition']):
            continue
        counts['hit_' + k] += 1
        if fam not in prior:
            counts['new_' + k] += 1
        hits.append(dict(source_id=s, thread=d['thread_id'], kind=k, family=fam,
                         prior='|'.join(sorted(prior.get(fam, ()))),
                         chars=len(d['text']), **m))
    counts['excluded_families'] = len(prior)
    counts['corpus_families'] = len(set(x['family'] for x in ids.values()))
    counts['new_hit_families'] = len(set(x['family'] for x in hits if not x['prior']))
    fp[str(Path(__file__).relative_to(ROOT))] = checksum(Path(__file__))
    out.mkdir(parents=True, exist_ok=True)
    write(out / 'hits.csv', hits)
    write(out / 'prior.csv', [dict(family=k, prior='|'.join(sorted(v))) for k, v in sorted(prior.items())])
    (out / 'retrieval.json').write_text(json.dumps(dict(counts=counts, sha256=fp), indent=2) + '\n')
    print(counts)


if __name__ == '__main__':
    screen(Path(sys.argv[1]))
