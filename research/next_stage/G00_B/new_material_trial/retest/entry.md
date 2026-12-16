# 从空输入到首份评分

在仓库根目录运行。只需 Python 标准库。每次选新的输入和输出目录，保留旧稿。原程序的 run.json 里 base 指向方法背景版本，实际复跑还要另记 git rev-parse HEAD。不要对当前留出表直接运行默认命令。

1. 先固定两项准备（本席沿用 O + M，对照 O + C）和已见材料清单。用 ID 查旧入选、旧报告点名、候选排名或展示，三者分开。考前提前要求与现场临时提问分写。没有提前指定就不填已知路线。
2. 用下列命令取**空表头**，从未看过原文的候选中另选一题。回读完整正文和本串评论。按同人同作品同场用唯一连续引文填表，角色按 INPUTS.md，保留未能指认的情况。原文只说老师的考查意图不能直接填具体题型。两场合述用 recall，另一个场次的同源引文也标上。多人或多作不能据同词合并。同场多行才填写 shared_sessions，代表行不映射自己。

~~~sh
D=research/next_stage/G00_B/new_material_trial
J=research/next_stage/B03/gate_joint
I=$D/retest/input
mkdir "$I"
for table in observations profiles evidence shared_sessions; do
    head -n 1 "$D/first_outputs/input/$table.psv" > "$I/$table.psv"
done
~~~

3. 先保存首次输入再调用。先看本批 heldout 的 coverage，确认 linked_sessions、typed_sessions、typed_with_outcome。按行和按来源族核算，未知题型留上下界。无评分行时不把空均值写成零。若只想看自己的行，用后面的命令，不打开历史成绩。

~~~sh
sha256sum "$I"/*.psv > "$D/retest/input.sha256"
python3 -B "$J/run.py" "$D/retest/run" --heldout "$I"
for file in coverage comparison pairs scores; do
    grep -E '^heldout,|,heldout,' "$D/retest/run/$file.csv" || true
done
~~~
