# H-profile deep research package

本包对应距离剖面 (H_{y,v}) 的两条研究路线。

- `H_profile_deep_research_zh.md` 是主报告，包含任务一和任务二的逐步推导、文献谱系、算法逐类标签以及明确的反例和适用边界。
- `verify_h_profile.py` 是可直接运行的代数核验脚本，检查松弛线性例子、旋转算子前向反例和奇异度量核空间警告。
- `references.bib` 是主报告使用的真实文献条目。
- `source_material/` 保留现有距离剖面稿件的核心源材料。
- `agent_memos/` 保留并行数学、文献和审稿审计备忘录，供继续深化或交给其他模型复核。

运行核验：

```bash
python verify_h_profile.py
```

输出中的 `status` 应为 `all_checks_passed`。

重要范围声明：

1. `alpha < 2/(1-kappa)` 只保证几何耗散项为正，不自动保证全局算法收敛。
2. (M\succeq0) 下的 (H^M) 首先是商空间对象。原空间收敛需要核空间恢复和预解式覆盖条件。
3. 单条一维 (H) 不能无条件替代 FBS、EG、FBF、OGDA 所需要的多点评估或历史状态。
