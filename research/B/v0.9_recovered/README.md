# B-v0.9-method2
入口：research/B-v0.9_research_report.md；文献学习表：research/literature_method_registry.csv。
data/ 冻结真实分析矩阵与约束；inputs/ 语义增量、来源与编码映射；analysis/ 结果与独立计算脚本；qc/ 检查及回读；inherited/ 原样B8和原始数据。
重算顺序（从解包后的任意目录调用对应脚本）：run_bounds.py, run_count_models.py, run_report_factors.py, run_hierarchical.py, run_semantic_profiles.py。Python 3，numpy pandas scipy scikit-learn threadpoolctl。脚本使用本包冻结输入。交互历史记录语义抽取和中间修正，不是无错误的一键脚本。各项预测和统计均已实际运行。外部文献仅列链接与阅读范围，不包含版权PDF。原V11完整ZIP需另保存，见 inherited/companion_assets.csv。
