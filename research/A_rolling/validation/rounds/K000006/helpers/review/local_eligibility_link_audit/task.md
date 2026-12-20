# K000006 Review 辅助核查：本校资格连接证据

你是独立辅助核查节点。父 Review 已完成并保存独立首读，现将这一明确问题交你并行核查。只访问本任务指明的包及工作区，不访问网络或 Library；不改提示词、知识工具、数据库与已有主稿，不提交。使用真实只读 knowledge.py 查询，实际读取后如实记录，不把检索片段冒充全文。无需派子节点。

## 工作区和入口

repo: /workspace/scratch/f6563645834d/.work/acceptance_checkout
run: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000006
database: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite
tool: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py
共同与角色阅读入口: run/packets/review/context.md（仅共同、研究指南、专题问题和工具范围；不要打开当前 research.md 或 drafts/）
工具约定: repo/research/A_rolling/DATA_TOOLS.md

## 具体问题

科研或竞赛在本校推荐资格中的作用，哪些材料已经报告实际认定或资格结果，哪些仅为预期、规则转述或外校机会？从已有成果到获得资格，独立条件、排序和时点是否能被一种高分或外校结果替代？请给父 Review 一份有反例辨别力的核查，并指出当前选定 LEG-A-LOCAL-ELIGIBILITY@5 是否需要修改，还是上层综合即可。

## 必读与可选

1. 完整读 input/reports/001.md，查询关联 claim A-LOCAL-ELIGIBILITY、observation 7、semantic k000005-huashui-recommendation-criteria --seq 5。
2. 亲自完整读 XH-46433E12F2、XH-9455D293E6、ZH-9D3A7C5B82 的标题、全文、全部采集评论。定向读 XH-FD3D463485、ZH-BC329DF30F、XH-409ADE5E25，说明范围；如果评论改变主张，展开相应完整上下文。
3. 用本轮 categories.json 的真实类别 CAT-000006 / CAT-000002 与具体关键词按需检索，检查是否存在“成果已取得但独立资格条件未过”或“外校机会不能替校内资格”的更直接边界，取得候选后读全文。查询与选择足够后收口，不为凑数量扩搜。
4. 关键比较须保留：34是推荐席数而非全体分母；同一人30与11是不同排序；两次雅思是6.5和7；化学作者两优营先于9月资格；预接收函和最终资格并非同一结果；不把“核对先后”写成“所有项目必须先资格再申外校”。

## 输出

在本 task.md 同目录写 report.md、reading_inventory.json、query_inventory.json、node_record.json。报告具体回答已证事实、解释限制、对综合新增认识及是否修订旧条的建议，并给 [src:块ID]、[report:ID@版本]；记录真实查询参数、分页、候选取舍和阅读范围。不要写无依据的精确数值或因果。

完成后回报实际 canonical task_name、输入路径、状态与产物。父 Review 将亲回采用的核心原文；SHA/bytes与全包QA由Main/Root处理。
