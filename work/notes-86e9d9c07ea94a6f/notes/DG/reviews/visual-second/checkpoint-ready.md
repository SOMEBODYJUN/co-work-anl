# DG 阶段二检查点交接

- RUN `notes-86e9d9c07ea94a6f`
- 复核代理 `/root/dg_visual_compare_repair`
- 阶段二状态　已完成，发现 1 条转写差异并完成 2 个正式文件的同步修订
- 逐区台账　`stage2-page-region-checks.json`，67 页、402 区、400 match、2 repaired
- 报告　`compare-report.md`
- 修订台账　`repair-log.md`

## Boss 运行的验证命令

在仓库根目录执行以下检查。

```bash
python -m json.tool work/notes-86e9d9c07ea94a6f/notes/DG/reviews/visual-second/participants.json >/dev/null
python -m json.tool work/notes-86e9d9c07ea94a6f/notes/DG/reviews/visual-second/stage2-page-region-checks.json >/dev/null
python - <<'PY'
import json
from pathlib import Path
p=Path('work/notes-86e9d9c07ea94a6f/notes/DG/reviews/visual-second/stage2-page-region-checks.json')
d=json.loads(p.read_text())
assert d['pages_expected']==67 and d['regions_expected']==402
assert len(d['regions'])==402
assert sum(x['status']=='match' for x in d['regions'])==400
assert sum(x['status']=='repaired' for x in d['regions'])==2
print('DG stage2 region ledger OK')
PY
python - <<'PY'
from pathlib import Path
needle=r'(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0.'
for rel in [
'work/notes-86e9d9c07ea94a6f/notes/DG/parts/p023-p044/source-transcript.md',
'work/notes-86e9d9c07ea94a6f/notes/DG/parts/p023-p044/study-notes.md']:
    s=Path(rel).read_text()
    assert s.count(needle)==1, rel
print('DG p034 equation synchronized')
PY
```

然后由 Boss 按当前仓库的实际 token 文件运行 scoped checkpoint。命令形式如下，token 路径只从仓库外的附带文件取得。

```bash
python work.py checkpoint work/notes-86e9d9c07ea94a6f \
  -m 'DG visual second compare and repair checkpoint' \
  --token-file <附带的 token 文件路径>
```

checkpoint 后应核对 `git status --short`、远端提交可见性和本次变更只落在 DG 复核与三段 DG 正文范围内。随后按 Boss 的真实 manifest、ledger 和 audit report 运行 `notes submit`，不要复用内容修改前的终审链。

## 冻结裁定

本轮成果可以作为**新的冻结候选**。由于 p0034 改动了正式正文，内容快照已经变化，旧的终审累计不能直接沿用。最终冻结前必须在该新快照上重跑结构审计，并完成规定的三轮新代理全量终审。三轮完成且审计通过后才可标记最终冻结。
