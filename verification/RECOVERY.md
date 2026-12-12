# 恢复与运行指南

## 本次实测
见 `replay_results.json` 与 `package_checks.json`。全部是整理期程序检查/重放，不是新实验、独立Agent复核或远端核对。
- 当前库快照：原SHA清单4项匹配，SQLite quick_check=ok，表/入口计数可再运行。JSONL导出保留原字段，`sha` 是原库来源哈希字段（本次未假定其为仅text的SHA）。
- V5-p2冻结包：在临时复制目录重放11组投影和17项CLI，runner status通过。输出里环境启动钩子可能有无关stderr警告，退出码和测试JSON留存；没有因此宣称语义质量全通过。
- 恢复B旧脚本：本次仅运行 `analysis/run_bounds.py`，退出码0，已有输出CSV字节无差异；不代表其他模型已经重跑。B缺少原ZIP中央目录，62项局部CRC检查不等于全包校验。

## 1 当前资料（标准库 Python 3.9+）
根目录：
```bash
python scripts/verify_package.py
python scripts/inspect_source.py ZH-6EE06AADEA --thread
python scripts/inspect_source.py ZH-F000228C4B
```
当前库原入口：`data/current/README_先读这里.md`。`queries.sql` 7条真实SQL（sqlite3 CLI可选）。Python SQLite只读打开：
```python
from pathlib import Path
import sqlite3
p = Path("data/current/current_fusion.sqlite").resolve()
with sqlite3.connect(p.as_uri()+"?mode=ro&immutable=1",uri=True) as c:
    print(c.execute("select count(*),count(distinct person_id) from application_analysis_wide where include=1").fetchone())
```
证据关系由 `facts`、`evidence`、`source_documents` 或 `current_fact_evidence` 找回；`application_state_claims` 记录各层依据；`program_detail_claims`/`current_application_detail` 查具体项目；`temporal_provenance` 查申请时点；`counts`和`reading_portfolio_counts`查总量。先读原说明，不自行把NULL转0。

## 2 A V5-p2真实旧运行时
标准库Python 3；冻结资产用临时副本（以下命令在副本根执行，先复制 `research/A/v5_p2/`，包括state数据库）。
```bash
python runtime/test_handoff_projection.py --frozen
python runtime/test_handoff_cli.py
python runtime/runner.py --db state/knowledge.sqlite status
python runtime/runner.py --db state/knowledge.sqlite lookup ZH-6EE06AADEA
python runtime/runner.py --db state/knowledge.sqlite next --source ZH-6EE06AADEA --out handoff/input.json
python runtime/runner.py --db state/knowledge.sqlite find '{"groups":[["双选","导师容量"],["培养机会","可接受","名额"],["优营","录取"]],"limit":15}'
```
前三条本次重放；后面三条来自旧真实入口，未在本次重跑。查看 `agent/RUN_V5.md`、p2顶部README和 `agent/QUANT_HANDOFF.md`。`ground/commit`、`v4_view export` 属于更新/导出操作，在副本进行，查询实际expected-revision，不能照抄旧示例数。A1–3没有统一新运行时，以原包README、实际输入输出和阶段记录恢复；不能假装存在全量增量合并脚本。独立评估答案 `quality/reading_regression_case.json` 不注入待测Agent。

## 3 B-v0.9恢复件
复制 `research/B/v0.9_recovered/` 至临时目录。需要 Python、numpy、pandas、scipy、scikit-learn、threadpoolctl（按实际import核得，历史精确依赖锁文件尚缺，不声称固定版本相同）。建议独立虚拟环境，记录实装版本；不要在冻结目录输出覆盖。
```bash
python -m venv .venv
# POSIX shell: source .venv/bin/activate
python -m pip install numpy pandas scipy scikit-learn threadpoolctl
mkdir -p qc
python analysis/run_bounds.py
python analysis/run_count_models.py
python analysis/run_report_factors.py
python analysis/run_hierarchical.py
python analysis/run_semantic_profiles.py
```
真实入口均来自恢复的源码。只有第一条研究脚本本次重放成功，其余尚未重跑。`qc` 为旧脚本可能写入的输出目录，不代表恢复了原QC文件；其它依赖或数据如缺需补原件。各脚本读取同目录 `data/`，输出 `analysis/` CSV，层级脚本还写 `qc/`。完整输入及输出查看源码、清单和旧README；不要执行 `executed_notebook_cells.py` 作为一条正式流水线，它是历史探索记录（包括已修正中间尝试和旧绝对路径）。
在副本中比较输出和冻结CSV、分组、模型假设、数值容差，特别注意历史计数脚本是12月11日修正之前的实现。综合报告的新似然、新项目模型等原代码不在本小包：补完整综合ZIP后才可重跑。当前冻结DB保留数据及审计线索，不等于完整实验代码。
