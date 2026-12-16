"""Find candidate threads through independently specified background and behavior queries."""
import argparse
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BODY = ROOT / 'data/sources/articles.jsonl'
CET = re.compile(r'(?:六级|CET.?6)(?:成绩|分数|英语|[\s:：，,]){0,6}(?:[3-7]\d{2}|已?通过|没过|未过|过了)')
RANK = re.compile(r'(?:综测|绩点|排名|专业|rk)[^\n。；]{0,13}(?:\d+\s*[/／%％]|第[一二三123])', re.I)
TIME = re.compile(r'(?:大[一二三四]|夏令营前|夏营前|报名前|申请前|当时|出分|成绩单|排名证明|加盖公章|报名时)')
BEHAVIOR = re.compile(r'(?:独立|负责|自己|我来|主导|本人|我的工作)[^\n。；！？]{0,15}(?:实现|编写|实验|搭建|复现|验证|开发|设计|推导|处理|算法|报告|训练|建模|后端|源码|代码|数据|模型)')
ASK = re.compile(r'(?:问[我了到]|追问|让[我你]|要求我|考官|评委|为什么|怎么做)[^\n。；！？]{0,30}(?:项目|论文|实验|验证|贡献|实现|模型|结果|指标|效果|分工|代码|竞赛|负责)')
OUTCOME = re.compile(r'优营|通过|淘汰|落选|录取|挂了|凉了|未过|offer', re.I)


def nearest(one, two):
    return min((abs(a.start() - b.start()) for a in one for b in two), default=10000)


def scan():
    old = set((HERE / 'prior_source_ids.txt').read_text(encoding='utf-8').splitlines())
    results = []
    with BODY.open(encoding='utf-8') as raw:
        for article in map(json.loads, raw):
            body = article['text']
            cet, rank, time, behavior, ask, result = (list(rule.finditer(body)) for rule in
                                                       (CET, RANK, TIME, BEHAVIOR, ASK, OUTCOME))
            for route in ('background', 'behavior'):
                if route == 'background' and not (cet and rank and time and ask and result):
                    continue
                if route == 'behavior' and not (behavior and ask and result and (cet or rank)):
                    continue
                gap = nearest(behavior, ask) if route == 'behavior' else min(nearest(cet, time), nearest(rank, time))
                results.append(dict(route=route, source_id=article['source_id'], title=article['title'],
                                    prior_touched=int(article['source_id'] in old), cet=len(cet), rank=len(rank),
                                    time=len(time), behavior=len(behavior), ask=len(ask), outcomes=len(result),
                                    distance=gap, first_ask=ask[0].start(), length=len(body)))
    return sorted(results, key=lambda r: (r['route'], r['prior_touched'], r['distance'], -r['ask'], r['source_id']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    findings = scan()
    with args.output.open('x', encoding='utf-8', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(findings[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(findings)
