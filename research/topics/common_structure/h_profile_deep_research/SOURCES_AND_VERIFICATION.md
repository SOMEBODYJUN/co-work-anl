# 检索与核验记录

本包使用的公开来源包括：

- https://nms.kcl.ac.uk/teemu.pennanen/cohSICON.pdf
- https://web.mit.edu/dimitrib/www/Eckstein_Bertsekas_D-R.pdf
- https://arxiv.org/abs/2109.11481
- https://arxiv.org/abs/2305.03605
- https://doi.org/10.1287/moor.2025.0863
- https://doi.org/10.1007/s10957-025-02680-x
- https://proceedings.mlr.press/v108/mokhtari20a.html
- https://proceedings.mlr.press/v151/gorbunov22a.html
- https://researchportal.ip-paris.fr/en/publications/escaping-limit-cycles-global-convergence-for-constrained-nonconve/
- https://mlanthology.org/tmlr/2023/bohm2023tmlr-solving/

主报告中的“没有找到直接使用 (H) 曲率推出普适超松弛区间”是检索结论，不是对整个文献宇宙的绝对断言。报告把已经核验的定理与本项目的候选推论分开书写。

复现实验：

```bash
python verify_h_profile.py
```

在本次打包前的输出为：

```text
{'kappa': 0.5, 'm': 0.75, 'relaxed_distance_ratio': 0.4,
 'alpha_geometric_limit': 4.0, 'profile_inequality_gap': 0.0,
 'rotation_forward_expansion': 1.09, 'status': 'all_checks_passed'}
```
