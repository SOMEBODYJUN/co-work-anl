"""Rank gate-question passages in the frozen article and comment corpus."""
import collections
import csv
import json
import re
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parents[5]
BASE = ROOT / 'research/next_stage/G01_B/batch_reports'
QUERIES = (
    '面试老师根据我简历里的科研项目提问 答辩展示我负责的部分 介绍一下研究的背景和方法 问了为什么这样做 有没有对比和消融 实验指标 结果怎么得到',
    '自我介绍完老师就问论文 这个工作是你自己做的吗 主要负责什么 如何实现 讲本科毕设和大创 担任分工 导师追问具体细节',
    '英文 PPT 汇报项目 以前做的课题 用什么模型 这个算法原理 为什么选这个方案 有什么局限 会怎么改 澄清自己贡献 发表在投的状态',
    '评委顺着我讲的竞赛和建模作品 你的模型怎麽建立 为什么选这个变量 假设条件 你负责什么 代码怎么写的 怎么处理数据',
    '复试考核老师根据我展示的研究问了 具体考查什么 原文是问 对这个项目又问 第一问 第二道问题 我回答 当时没有答出来',
    '夏令营预推免面试的问题 考官让我介绍以前自己做的研究 追问当时思路 实验方案 和老师交流参加考核 个人面试',
)
GATE = re.compile(r'面[试談谈]|复试|复考|考核|答辩|机试|面评|笔试|入营|营员|预推免|优营|选拔|推免')
WORK = re.compile(r'科研|项目|论文|稿件|课题|实验|模型|大创|大挑|科创|毕设|毕业设计|成果|简历|比赛|竞赛|建模|算法|代码|研究经历|工作')
ASK = re.compile(r'追问|提问|问题|问到|问了|就问|会问|问过|问我|被问|一问|问的|抽问|问及|询问|问了些|考察|考查|让我|叫我|要求|解释|讲一下|介绍|答不上|答不出|没答|回答|让我讲|怎么做|为何|为什么|问[：:]')
LOCATOR = re.compile(r'(?:老师|面试官|考官|评委|教授|导师|师兄|师姐).{0,24}(?:追问|问|让我|叫我|提到|想了解)|根据.{0,15}(?:简历|PPT|科研|成果)|(?:研究|项目|论文|竞赛|实验|简历).{0,12}(?:细节|提问|问题|问|追问|答辩)|(?:主要|具体|详细).{0,4}(?:负责|贡献|分工)|面试.{0,12}(?:问题|提问|问|考查|考察)|(?:第[一二三四1234]个问题|问[：:])', re.I)
CUE = re.compile(r'我|本人|笔者|答主|楼主|po主',re.I)
OUTCOME = re.compile(r'优营|录取|候补|offer|通过|合格|没过|淘汰|被刷|未过|失败|第[一二三四五六七八九\d]+|得分',re.I)

def docs(path):
    with path.open(encoding='utf-8') as f:
        return [json.loads(line) for line in f]

def ids(path, column, delimiter=','):
    with path.open(encoding='utf-8') as f:
        return {row[column] for row in csv.DictReader(f, delimiter=delimiter)}

def windows(text):
    if len(text) <= 500:
        yield 0, text
    else:
        for start in range(0, len(text) - 240, 240):
            yield start, text[start:start+500]

def calculate():
    articles = docs(ROOT / 'data/sources/articles.jsonl')
    comments = docs(ROOT / 'data/sources/comments.jsonl')
    threads = {row['source_id']: row for row in articles}
    comments_by = collections.Counter(row['thread_id'] for row in comments)
    parts = [(d['thread_id'], d['source_id'], start, p)
             for d in articles+comments for start,p in windows(d['text']) if p]
    vectorizer = TfidfVectorizer(analyzer='char', ngram_range=(2,4), min_df=2, sublinear_tf=True, dtype=np.float64)
    matrix = vectorizer.fit_transform(part[3] for part in parts)
    query = vectorizer.transform(QUERIES)
    similarities = (matrix @ query.T).toarray().max(axis=1)
    best = {}
    cue_maximum = collections.defaultdict(int)
    for (thread, src, start, part), similarity in zip(parts, similarities, strict=True):
        gate = min(3, len(GATE.findall(part)))
        work = min(3, len(WORK.findall(part)))
        ask = min(3, len(ASK.findall(part)))
        link = min(2, len(LOCATOR.findall(part)))
        first = bool(CUE.search(part))
        result = bool(OUTCOME.search(part))
        cues = 12 * gate + 6 * work + 10 * ask + 18 * link + 6 * first
        cue_maximum[thread] = max(cue_maximum[thread], cues)
        score = similarity + .012*gate + .006*work + .010*ask + .018*link + .006*first
        if thread not in best or score > best[thread][0]:
            best[thread] = (score, similarity, src, start, gate, work, ask, link, first, result)
    prior = set((BASE/'first_gate_window/prior_ids.txt').read_text().split())
    coverage = {}
    for folder in ('first_gate_window', 'own_work_window', 'third_gate_window_20261217', 'fourth_gate_window_20261217'):
        for source in ids(BASE/folder/'candidates.csv', 'source'):
            coverage[source] = folder
    previous_read = ids(BASE/'first_gate_window/input/observations.psv', 'source_id', '|')
    for folder in ('third_gate_window_20261217', 'fourth_gate_window_20261217',
                   'fifth_semantic_window_20261217'):
        previous_read.update(ids(BASE/folder/'selected.csv', 'source'))
    previous_read.update(ids(BASE/'own_work_window/candidates.csv', 'source'))
    for source in ids(BASE/'fifth_semantic_window_20261217/selected.csv', 'source'):
        coverage[source] = 'fifth_semantic_window_20261217'
    a_coverage = ROOT/'research/next_stage/G01_A/coverage_release.csv'
    with a_coverage.open(encoding='utf-8') as file:
        a_status = {r['source_id']:r['release_status'] for r in csv.DictReader(file)}
    for source in threads:
        best.setdefault(source, (0., 0., '', 0, 0, 0, 0, 0, False, False))
    for rank, (source, b) in enumerate(sorted(best.items(),key=lambda i:(-i[1][0],i[0])), 1):
        d = threads[source]
        score, sim, peak, start, gate, work, ask, link, first, result = b
        yield dict(
            rank=rank, source=source, platform=source.split('-')[0],
            prior=coverage.get(source, 'older_prior' if source in prior else ''),
            recent_full_read=int(source in previous_read), a_status=a_status[source],
            characters=len(d['text']), comments=comments_by[source],
            score=f'{score:.6f}', cosine=f'{sim:.6f}', peak=peak, offset=start,
            gate_cues=gate, work_cues=work, question_cues=ask, link_cues=link,
            first_person=int(first), outcome_cue=int(result), cue_maximum=cue_maximum[source],
        )

if __name__ == '__main__':
    import sys
    rows = list(calculate())
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
