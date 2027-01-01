# DG notes submit 计划

当前阶段不执行 `notes submit`。原件和三段合稿已留存，任务继续保持 `claimed`。

## 还需完成

1. 由协调者将 A/B/C 三段合并到 `work/notes-86e9d9c07ea94a6f/notes/DG/project/`，生成真实 `manifest.json`（覆盖 PDF、67 页、每页六区及全部图像哈希）。不要复制或伪造空台账。
2. 建立 `content-plan.json` 与 `ledger.json`。每个源单元要有页、像素框、区域、转写目标、学习稿目标和证据。三份正文需要形成双向 source-to-target 映射，疑字、恢复、旧稿范围按实际内容记录。
3. 将 `VISUAL_SECOND` 阶段二对照写入独立报告。阶段一的 67 页/402 区盲读不能代替阶段二，也不能代替三轮全稿 REVIEW。
4. 对 C 交接列出的 14 个字形位置及 A/B 现有未决逐项回原图，保存候选、前向/反向核验、回图依据和更新后的正文/台账。若仍无法唯一恢复，保留 `unresolved`，由审计报告产生自主恢复队列，不能把它写成已解决。
5. 冻结正文和台账后，连续完成三轮全量独立 REVIEW。每轮必须绑定同一当前快照，使用新代理/session，覆盖 67 页、402 区、全部 source/target/recovery/issue ID，并保存盲读与对照报告。
6. 发布两份正文到 `output/DG/source-transcript.md` 和 `output/DG/study-notes.md`，使其哈希与审计 ledger 工件完全一致。
7. 运行：

```bash
python .agents/skills/math-notes-evidence-audit/scripts/audit.py check \
  --manifest work/notes-86e9d9c07ea94a6f/notes/DG/project/manifest.json \
  --ledger work/notes-86e9d9c07ea94a6f/notes/DG/project/ledger.json \
  --report work/notes-86e9d9c07ea94a6f/notes/DG/project/audit-reports/final.json
```

8. 只有当 audit 返回 `audit_pass=true`、`content_resolved=true`、`unresolved_count=0`、三轮终审完整且正文哈希一致时，才执行：

```bash
python work.py notes submit notes-86e9d9c07ea94a6f --note DG \
  --manifest work/notes-86e9d9c07ea94a6f/notes/DG/project/manifest.json \
  --ledger work/notes-86e9d9c07ea94a6f/notes/DG/project/ledger.json \
  --report work/notes-86e9d9c07ea94a6f/notes/DG/project/audit-reports/final.json
```

## 当前禁止宣称

目前不能宣称已验收、已发布、三轮复核完成、疑字清零、零遗漏或数学无错。`selftest.py` 的 47 项通过只说明审计脚本自身回归测试通过。
