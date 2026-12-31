#!/usr/bin/env python3
"""Index every uploaded problem environment and algebra task; do not select tasks."""
from pathlib import Path
import collections
import json
import re

ROOT = Path(__file__).resolve().parents[1]
KINDS = ('xexample', 'xexercise', 'xthought', 'xreferenceproblem')


def enum_parts(body):
    token = re.compile(r'\\begin\{enumerate\}(?:\[[^\]]*\])?|\\end\{enumerate\}|\\item(?:\[[^\]]*\])?')
    stack, items, group = [], [], 0
    for m in token.finditer(body):
        t = m.group()
        if t.startswith(r'\begin'):
            if not stack:
                group += 1
            stack.append(0)
        elif t.startswith(r'\end'):
            if stack:
                stack.pop()
        elif stack:
            stack[-1] += 1
            key = 'e' + str(group) + '.' + '.'.join(map(str, stack))
            items.append({'id': key, 'start': m.start(), 'depth': len(stack), 'path': tuple(stack)})
    if not items:
        return [{'id': 'whole', 'start': 0, 'end': len(body), 'text': body}]
    leaves = []
    for i, item in enumerate(items):
        nxt = items[i+1] if i+1 < len(items) else None
        if nxt and nxt['depth'] > item['depth']:
            continue
        end = nxt['start'] if nxt else len(body)
        leaves.append({'id': item['id'], 'start': item['start'], 'end': end, 'text': body[item['start']:end]})
    return leaves


def analysis():
    rows = []
    start_re = re.compile(r'\\begin\{(' + '|'.join(KINDS) + r')\}(?:\[([^\]]*)\])?')
    headings_re = re.compile(r'\\(section|subsection|subsubsection)\*?\{([^\n]*)\}')
    for f in sorted((ROOT/'原题/数分/chapters').glob('ch*.tex')):
        raw = f.read_text()
        chapter = int(f.stem[2:])
        headings = list(headings_re.finditer(raw))
        sec = ''
        counts = collections.Counter()
        for n, m in enumerate(start_re.finditer(raw), 1):
            kind, label = m.groups()
            end_tag = r'\end{' + kind + '}'
            end = raw.find(end_tag, m.end())
            if end < 0:
                raise ValueError((f, m.start(), 'unclosed problem'))
            # Problem environments in the uploaded sources do not nest in themselves.
            counts[kind] += 1
            context = [h.group(2) for h in headings if h.start() < m.start()][-3:]
            body = raw[m.end():end]
            clean = re.sub(r'\\TrainingMark\{[^}]*\}', '', body)
            after = raw[end + len(end_tag):]
            adj_solution = ''
            sol = re.match(r'\s*\\begin\{(xproof|xsolution)\}', after)
            if sol:
                stop = after.find(r'\end{' + sol.group(1) + '}', sol.end())
                if stop >= 0:
                    adj_solution = after[sol.end():stop]
            rows.append(dict(id=f'MA-{chapter:02d}-{n:03d}', book='MA', chapter=chapter,
                kind=kind, label=label or '', section=' / '.join(context),
                source=str(f.relative_to(ROOT)), line=raw.count('\n',0,m.start())+1,
                start=m.start(), body_start=m.end(), end=end+len(end_tag),
                text=clean, parts=enum_parts(clean), adjacent_solution=adj_solution))
    return rows


def algebra():
    f = ROOT/'原题/高代/完整原题.md'
    raw = f.read_text()
    hs = list(re.finditer(r'^## (.+)$', raw, re.M))
    rows = []
    for i, m in enumerate(hs):
        title = m.group(1)
        original = re.search(r'C(\d{4})-([A-Z]+)-([\dA-Za-z-]+)', title)
        ex = re.search(r'例\s*(\d+)\.(\d+)', title)
        if not original and not ex:
            raise ValueError('Unrecognized algebra task heading: '+title)
        chapter = int(original.group(1)) if original else int(ex.group(1))
        end = hs[i+1].start() if i+1<len(hs) else len(raw)
        body = raw[m.end():end]
        # Top-level editorial section headings between two tasks do not belong to a question.
        body = re.split(r'^# ', body, maxsplit=1, flags=re.M)[0]
        clean = re.sub(r'🔴 A |🔵 D |🟠 B |🟣 M ', '', title)
        rows.append(dict(id=f'LA-{chapter:02d}-{sum(r["chapter"]==chapter for r in rows)+1:03d}',
            book='LA',chapter=chapter,kind=original.group(2) if original else 'EX',
            label=clean,section='',source=str(f.relative_to(ROOT)),
            line=raw.count('\n',0,m.start())+1,start=m.start(),body_start=m.end(),end=end,
            text=body,parts=[{'id':'whole','start':0,'end':len(body),'text':body}],adjacent_solution=''))
    return rows


def main():
    rows = analysis()+algebra()
    out = ROOT/'研究记录/题目清点.jsonl'
    out.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    chunks = ROOT/'研究记录/题面分章'
    chunks.mkdir(exist_ok=True)
    summary = []
    for book in ['MA','LA']:
        for chapter in sorted({r['chapter'] for r in rows if r['book']==book}):
            rs = [r for r in rows if r['book']==book and r['chapter']==chapter]
            (chunks/f'{book}-{chapter:02d}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs))
            summary.append(dict(book=book,chapter=chapter,parents=len(rs),parts=sum(len(r['parts']) for r in rs),kinds=dict(collections.Counter(r['kind'] for r in rs))))
    (ROOT/'研究记录/清点统计.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'parents':len(rows),'parts':sum(len(r['parts']) for r in rows),'chapters':summary},ensure_ascii=False))


if __name__=='__main__':
    main()
