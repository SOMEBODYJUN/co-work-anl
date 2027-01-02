# Minecraft Java · 菠萝专属世界工作站

当前主线依据用户 2027-01-02 的明确选择：Minecraft Java，纯云端开发，可恢复工作站已完成；当前菠萝模型已被用户确认冻结；主线为中国古墓探索整合包的读创工作台、内容设计与施工管线，犬照料独立完善，家庭小世界退出主线。目标是本人导入整合包直接游玩的丰富专属世界，优先复用成熟 Minecraft 机制、模组、地图与资源。

- 仅在 work/ai-workstation 工作。打开后先读根 README、minecraft/HANDOFF.md、minecraft/README.md 和实际 Git 状态，从真实断点继续。附带 work.py 使用明确分支和仓库外 Token 文件，不用研究分支默认参数。
- 当前基线 Minecraft 1.21.1 / NeoForge 21.1.269 / JDK21 / Gradle9.2.1，以 minecraft/locks 为准。核心候选模组须先验证版本、依赖、许可和共同运行，候选列表不等于已安装成果。
- 用户已授权任务内自主找资料、开发、获取资源、修改、构建、测试、提交和推送，普通工程无需重复确认。本轮已授权只读参考其他研究分支的通用清洗流程；不把原学科资料/数据库迁入MC。非项目个人数据、账户和系统设置不在范围内，不另收费或扩展账户权限。
- 入口 python workstation.py。先 bootstrap 再 doctor，使用 .state 内的预制工具和缓存，不全局安装、不改系统 PATH/代理/时区。机器 CA、代理和临时 Xauthority 必须现场生成，不复用旧绝对路径或端口。
- 若 Work 环境提供 /opt/codex/browser-runtime/acs-proxy-ca-bundle.pem，调用 Git/work.py 时临时设置 GIT_SSL_CAINFO 指向它；不关闭 TLS 验证、不写全局 Git 配置。bootstrap 会自动处理本次环境 CA 和动态代理。
- 源码、版本锁、来源、构建配方与接续记录进 Git，可分发大型预制资源进配套 Release。Minecraft 本体/衍生缓存、账号、密钥、个人配置和机器证书库不进环境包；在线接续必须固定来源、摘要和实际可执行入口。
- 现有小屋是技术示例，家庭地图并非当前优先。菠萝与犬用品的真实进度见 minecraft/HANDOFF.md；古墓 16 类、64 例在 minecraft/design/tombs/，文字与抽象图不代表已搭建。不能把参考图或几何测试称为成品。
- 宠物依赖 DTN 1.19.4 为混合许可。仅用 tools/prepare_doggy.py 按固定提交过滤准备本地源码；不取整包或音频，不把上游源码或本地重编依赖 JAR 放进公开 Git/Release。我们自己的代码、模型与配方可入库。对外整合包另核查分发方式。
- 保持云端非音频资产测试策略，不启用默认全量音频下载；不获取或打包受保护音乐。不制作视频或以动图变相交付，可交付真实游戏静态截图与运行代码。
- 自制资源遵循 MC 几何、材质和灯光体系，在客户端检查尺度、遮挡、碰撞、交互与切换。角色不对称斑纹不能用简单镜像代替所有朝向。
- 存档先正常退出再备份，还原只允许新名字，不覆盖 saves；升级在副本验证。本人 Windows 的最新进度须明确上传或授权同步后才能维护，不承诺任意跨版本/删模组无损。
- 本轮按用户明确授权使用 GPT-6.3 Astra / ultra，允许负责人再拆独立子任务；所有人共享完整本轮上下文并明确文件归属。必要的独立复核沿用该模型与档位。根代理统一提交，修复后验证受影响项。
- 实质进展及时提交推送，minecraft/HANDOFF.md 写明路径、验证、问题与下一步。新环境须从发布资源真实恢复并启动客户端，不以说明文档或编译成功代替游戏验收。

旧 Personal Proxy 已发行产品及源码独立保留，原合同 docs/CONTRACT-v3.3.md 不再定义本轮范围。旧桌宠、私人环境和其他产品本轮不运行、不改动；根入口转为 Minecraft，不删除独立成果。

最新主入口是 minecraft/design/studio-v1/README.md，先读 CONTEXT.md、ROLES.md、SPEC.md、pilot/README.md 和任务状态。用户明确改为边读原文、边分类、边设计、边入库；不以前置 Claim/Research/Review 链阻塞创作。三路循环为 A 原件读创、B 组合、C 深化。规则须明确玩家动作、状态、代价、MC落点与验收；岗位、恐怖、机关与交易按游戏体验设计，不反复作现实/虚构区分。Source、可选 Knowledge、Design、Task 共用 studio.py 的可恢复 SQLite/JSON；语义创作和实际派模型由宿主执行，不虚构无人值守服务。

本轮上传的三份原件可在授权工作区直接读取，studio_sources.py 按摘要绑定和定位；Git仅保存原创摘要/设计、索引、任务与脱敏快照，全文、导出和提取页放 .state，不上传原件。真实断点先恢复 pilot/checkpoint.json，不用初始空队列覆盖进度。冻结模型仍以 research-expansion/model-freeze.json 为准。旧 research-expansion 和其 validate_design_bundle.py 是历史协议/回归，不作为新卡门槛。

先定可直接使用的内容生产流程与建设前任务树，再另开施工；工作台测试不能称为MC游戏实测。后续声音先定文字规格，再独立生成原创配乐/音效/配音，保持既有依赖非音频获取策略。
