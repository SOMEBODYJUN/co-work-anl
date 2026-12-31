"""复算随包自举法样例，保存 CPU 结果，并可从上次结果接续生成 Word 核对表。"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


def save_new(target, content):
    # 同目录一次发布完整文件。两次运行碰到同一个目标时，已有文件优先。
    with tempfile.TemporaryDirectory(dir=target.parent) as stage:
        temp = Path(stage) / target.name
        temp.write_bytes(content)
        if os.name == 'nt':
            temp.rename(target)  # Windows rename refuses to replace an existing file.
        else:
            os.link(temp, target)


def review(case, compute_only, phase, log):
    if not re.fullmatch(r'[\w-]{1,40}', case):
        raise ValueError('样例名只接受 1–40 个字母、汉字、数字、下划线或连字符')
    record = Path(os.environ.get('LOCALAPPDATA', '')) / 'PersonalProxy/install.json'
    if not record.is_absolute() or not record.is_file():
        raise ValueError('未找到本机装配记录。请先在 Windows 完成工作站装配。')
    paths = json.loads(record.read_text(encoding='utf-8-sig'))['paths']
    station = Path(paths['Root']) / 'stations/learning'
    source = station / 'bootstrap_mean.py'
    out = Path(paths['Personal']) / 'Study' / ('Bootstrap-' + case)
    if not all(Path(paths[key]).is_absolute() for key in ('Python', 'Root', 'Personal', 'Packages')):
        raise ValueError('装配记录中的根目录或解释器不是绝对路径，请核对 install.json。')
    result, report = out / 'cpu.json', out / '复算表.docx'
    for path in (out, result, report):
        if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
            raise ValueError(f'样例位置已有链接，请换一个样例名：{path}')
    out.mkdir(parents=True, exist_ok=True)
    phase('核对 Notebook 和 CPU 脚本')
    book = json.loads(source.with_suffix('.ipynb').read_text(encoding='utf-8'))
    cells = [''.join(c['source']) for c in book['cells'] if c['cell_type'] == 'code']
    if cells != [source.read_text(encoding='utf-8')]:
        raise ValueError('Notebook 与脚本内容不同，停止复用。请核对学习包。')
    python = [paths['Python'], '-I', '-B', '-X', 'utf8']
    version = subprocess.check_output(python + ['--version'], text=True).strip()
    inputs = {'script_sha256': sha256(source.read_bytes()).hexdigest(), 'python': version}
    phase('核对已保存结果' if result.exists() else '运行 CPU 样例')
    if result.exists():
        previous = json.loads(result.read_text(encoding='utf-8'))
        output = previous['stdout']
        if previous['inputs'] != inputs or previous['sha256'] != sha256(output.encode()).hexdigest():
            raise ValueError('脚本、环境或结果已改变。已保留原件，请换一个样例名重新复算。')
        log('复用已核对的结果', str(result))
    else:
        if report.exists():
            raise FileExistsError(f'已有文档，未重算。请换一个样例名：{report}')
        output = subprocess.check_output(python + [str(source)], text=True, encoding='utf-8')
        item = {'inputs': inputs, 'stdout': output, 'sha256': sha256(output.encode()).hexdigest()}
        save_new(result, json.dumps(item, indent=2).encode())
        log('已保存 CPU 结果', str(result))
    log(output.strip())
    if compute_only:
        return
    if report.exists():
        log('已有文档，保留现状，未覆盖或重新验证', str(report))
        return
    phase('生成可编辑的 Word 核对表')
    values = re.fullmatch(
        r'n=4\s+resamples=256\s+mean=5\.000\s+analytic=(\d+\.\d{6})\s+exact=(\d+\.\d{6})'
        r'\s+Monte Carlo=(\d+\.\d{6})\s+ordinary sample SE=(\d+\.\d{6})\s*', output)
    if not values or not all(x in cells[0] for x in ('(2, 3, 6, 9)', 'Random(741)', 'range(50_000)')):
        raise ValueError('当前讲义只适用于原始四数样例，请先核对脚本及输出格式。')
    analytic, exact, simulated, ordinary = values.groups()
    text = rf"""# 给定四个数，重抽均值有多大波动？

本次用 {version} 在 CPU 上运行 bootstrap_mean.py。已核对同名 Notebook 的代码单元。

从 2、3、6、9 中等概率、有放回地独立抽四次。样本均值为 5.000000，
共有 $4^4=256$ 个等可能的有序结果。均值相同的不同序列仍然分别计入。

| 计算方法 | 标准误 | 核对依据 |
|:-------------------|------------:|:-----------------------------------------|
| 解析计算 | {analytic} | 单次抽取的方差为 30/4 |
| 完整枚举 | {exact} | 256 个均值的总体标准差 |
| 随机模拟 | {simulated} | 种子 741，50,000 个均值的样本标准差 |
| 常用样本估计 | {ordinary} | 样本方差的分母改为 3 |

条件标准误为 $\sqrt{{30/(4\times 4)}}$。增加模拟次数不能消除方差分母的差异，
也无法据此断定真实总体的分布。

在 stations/learning 下用套件 Python 运行 bootstrap_mean.py 即可复算。
解析与枚举的绝对差应小于 10⁻¹²，解析与模拟的绝对差应小于 0.03。

方法见 [Efron (1979)，第 2 节，式 (2.4)–(2.5)](https://doi.org/10.1214/aos/1176344552)。
样本为课堂合成数据。原始输出保存在同目录的 cpu.json。
"""
    pandoc = Path(paths['Packages']) / 'learning-33/pandoc/pandoc-3.15/pandoc.exe'
    if os.name != 'nt':
        pandoc = Path(paths['Pandoc'])
    if not pandoc.is_absolute() or not pandoc.is_file():
        raise ValueError(f'未找到 Pandoc。保留 CPU 结果，修复学习与文档模块后可接续：{result}')
    # Explicit output is required by Windows Pandoc for a binary DOCX target.
    # Publish only a complete generated file, without replacing a user's document.
    with tempfile.TemporaryDirectory(prefix='docx-', dir=out) as temporary:
        generated = Path(temporary) / 'review.docx'
        subprocess.run([str(pandoc), '--sandbox', '-f', 'markdown', '-t', 'docx',
                        '--output', str(generated)], input=text.encode('utf-8'), check=True)
        save_new(report, generated.read_bytes())
    log('已生成', str(report))


if callable(globals().get('phase')) and callable(globals().get('log')):
    # Antigravity Dynamic Workflows supplies phase, log and args.
    review(args.get('case', '读书会'), args.get('compute_only', False), phase, log)
elif __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', default='读书会', help='独立样例名，默认读书会')
    parser.add_argument('--compute-only', action='store_true', help='只保存 CPU 结果，稍后去掉该参数接续')
    options = parser.parse_args()
    try:
        review(options.case, options.compute_only, print, print)
    except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'复算未完成。请核对装配记录和原始文件，已保存的结果将保留。{error}\n')
