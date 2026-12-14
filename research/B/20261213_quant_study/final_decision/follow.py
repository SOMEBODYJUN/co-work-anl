"""Independent expansion after reading wait-list hits. No use of their labels as inputs."""
from filter import B, HERE, ROOT, TOPIC, csv, re, sys, Path, json, checksum, dataset, write

ADJACENT=re.compile('直博|预录取|夏营|进营|拟录取|导师|offer',re.I)
NEW=re.compile(
    '捞|锁定|解锁|放出名额|轮到|补位|备胎|排队|顺延|鸽穿|备选|第二批|转正|替上|过期|临时扩招|补招|名额补|'
    '倒计时|时限|即将截止|快截止|回复期限|等到|等我通知|补名单|顺位|补报|等待名单|拖到|等不起|等不及|'
    '给.{0,4}时间考虑|反悔|毁约|回绝|等了|过时不候|回电|确认时间|意向确认|保留名额|留名额|限时|过时作废|'
    '分钟内|小时内|同意之前|那天.{0,8}补|电话.{0,10}补'
)
OTHERS=re.compile('候补|递补|补录|补到|候选名单|替补|waiting|备取|捞',re.I)


def expand(out):
    docs, ids, _, _, marked = dataset()
    base=HERE/'locked/selected.csv'
    with base.open() as fh:
        exclude={r['family'] for r in csv.DictReader(fh)}
    assert len(exclude)==48
    rows=[]
    for s,d in sorted(docs.items()):
        f=ids[s]['family']
        if f in marked or f in exclude:
            continue
        t=docs[d['thread_id']]
        u=t['title']+t['text']+d['text']
        lane=0
        if TOPIC.search(u) and NEW.search(d['text']):
            lane=1
        elif (TOPIC.search(u) or ADJACENT.search(u)) and OTHERS.search(d['text']):
            lane=2
        if lane:
            rows.append(dict(source=s,thread=d['thread_id'],source_sha=d['sha'],family=f,lane=lane,length=len(d['text'])))
    out.mkdir(parents=True,exist_ok=False)
    write(out/'expansion.csv',rows)
    record=dict(sources=len(rows),families=len({r['family'] for r in rows}),
                sha256={p.name:checksum(p) for p in [base, HERE/'follow.py',HERE/'FOLLOW.md',HERE/'locked/frame.json']})
    (out/'expansion.json').write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
    return record


if __name__=='__main__':
    print(expand(Path(sys.argv[1])))
