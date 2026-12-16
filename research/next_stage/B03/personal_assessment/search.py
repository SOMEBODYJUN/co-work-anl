"""Find first-person personal-assessment candidates in the frozen corpus."""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / 'data/sources'
PATTERNS = {
    'module_value': re.compile(
        r'(?:面试|复试|机试|笔试|答辩|复核)(?:单项|个人)?(?:成绩|分数|排名|得分)'
        r'[^。！？!?\n；;，,]{0,12}?(?:\d{1,3}(?:\.\d+)?\+?(?![\d.分钟])|第[一二三四五六七八九十]+|满分|优异|及格|通过)'
        r'|(?:面试|复试|机试|笔试|答辩)(?:拿了|拿到|得了|考了|是|：|:)\s*'
        r'(?:\d{1,3}(?:\.\d+)?分(?!钟)|第[一二三四五六七八九十\d]+名|满分|通过)'
        r'|(?:面试|复试|机试|笔试|答辩)[^。！？!?\n；;]{0,36}?(?:我|本人|自己)[^。！？!?\n；;]{0,12}?(?:排第|第)[一二三四五六七八九十\d]+'
        r'|(?:最后|面试)成绩\d+个人排第[一二三四五六七八九十\d]+'),
    'action_and_outcome': re.compile(
        r'(?:被问|追问|提问|老师问|让我|问我|考官|讲了|汇报)[^。！？!?\n；;]{0,45}(?:项目|大创|代码|论文|建模|竞赛|分工|科研|做过)'),
    'ranked_or_pass': re.compile(
        r'(?:面试|笔试|机试|答辩)[^。！？!?\n；;，,]{0,14}(?:第[一二三四五六七八九十\d]+(?:名|/)|\d+(?:\.\d+)?分(?!钟)|过了|通过了|未通过|没过|没通过|不合格)'
        r'|(?:通过了|未通过|没通过|没过)(?:第[一二两三]轮|该轮|一面|二面|项目)?(?:的)?(?:面试|笔试|机试|答辩)')
}
FIELDS = ['kind', 'id', 'thread', 'title', 'route', 'start', 'end', 'evidence']


def hits():
    for filename in ('articles.jsonl', 'comments.jsonl'):
        with (SOURCE / filename).open(encoding='utf-8') as file:
            for raw in file:
                item = json.loads(raw)
                content = item['text']
                common = [item['kind'], item['source_id'], item['thread_id'], item['title']]
                for match in PATTERNS['module_value'].finditer(content):
                    yield [*common, 'module_value', *match.span(), match[0]]
                for match in PATTERNS['ranked_or_pass'].finditer(content):
                    if PATTERNS['action_and_outcome'].search(content, max(0, match.start() - 220), match.end() + 220):
                        yield [*common, 'action_near_outcome', *match.span(), match[0]]


if __name__ == '__main__':
    writer = csv.writer(sys.stdout)
    writer.writerow(FIELDS)
    writer.writerows(hits())
