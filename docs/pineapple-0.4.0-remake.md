# 菠萝之王0.4.0重做记录

状态：五景的美术、动作、渲染与互动重做已完成，Windows安装、界面和升级复验通过，[0.4.0已发布](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/pineapple-king-v0.4.0)。用户电脑尚未安装；用户尚未评价这一版实际美术。

用户否决0.3.0实际运行的美术、动作、环境和接触效果。R31认可的10张图板仍为本次画风基准。0.3.0功能测试不作为新一轮视觉质量通过的依据。

## 最终实现

94张生产原图（角色70、场景物件24）、1497个帧条目、304组动作。生成PNG直接供游戏采样，源图、尺寸、矩形和锚点均已保存。生产入口为artwork/pineapple/neighborhood-0.4.0的package.json及scripts/pineapple-art-merge.py；默认完整清单，开发用partial不能进入正式配方。

- 主人和菠萝八向步态、起停、坐起、起卧、饮水、吃饭及接触动作分别制作，左右不水平镜像耳色。每组动作采用共用物理比例，换装使用完整躯体姿势。逐格斑点和衣褶仍有细微变化。
- 小屋、门厅、后廊、小径和球院使用生成的底图及独立互动件。夜版小屋有独立暗部与窗景，开伞、围栏、门框、柜、碗中水粮等状态已补齐。
- 1536×1026直接Canvas2D保留画面细节；限4项图像并发载入，只预载当前衣装，换下后淘汰。世界比例、输入、碰撞、角色和物件接触共用米制坐标。
- 掌、项圈、鼻、爪、工具与家具锚点对位。末段超过0.44米时真实寻路；低帧率保留接触帧及累计时间。牵绳限制、门叶切换、脚点、沙发/狗窝遮挡和门槛通行已复核。
- 保留五景的44个视觉ID、38目标、103动作及20项衣装/装备数据。默认控制主人，菠萝自主跟随，临时竞技接管仍可用；四小时有效游玩为一天。

沿用固定上游4ce34b1与仓库maodie、neighborhood两层补丁，定制聊天、流式、Provider、经典地图、三种桌宠皮肤和旧存档保持兼容。identifier仍为com.maodie.personal-proxy。

图片实际调用image_gen。GPT-6.3 Astra ultra承担角色、场景、交互分工与工程；绘图工具不提供可核验的底层模型名称和版本，因此不能确认Sunbrust 2.6，也未将指定型号记为已满足。

## 源码与发行证据

安装器源码[8c37531](https://github.com/SOMEBODYJUN/co-work-anl/commit/8c37531e4adfeceda2a4aab73190be6568d6a607)，最终复验head为7f69738。后者仅改CI复用和旧版注册样本的压缩/时限，全部生产输入一致，复用同一安装器。

严格配方通过222项前端测试、lint、17项发行核对；Windows另通过42项Rust测试。普通键鼠、独立构图和原生Windows证据分开保存：

- [浏览器连续操作](../artwork/pineapple/neighborhood-0.4.0-preview/browser/README.md)：76张原始PNG、逐图输入与摘要。
- [静态构图](../artwork/pineapple/neighborhood-0.4.0-preview/art-review/README.md)：27张图，标明20张初轮候选与7张最终复拍，不冒充连续游玩。
- [安装版Windows](../artwork/pineapple/neighborhood-0.4.0-preview/windows/README.md)：90张原始PNG、3份报告和逐文件摘要。成功流水线53179181364，主线90次提交/7次读回、衣装63次/4次读回、夜间2次、聊天/设置及活动世界保存退出均通过。逐版升级矩阵完整通过，具体样本边界见[验收页](pineapple-0.4.0-acceptance.md)。

安装器137111033字节，SHA-256：0941a735b30b4b1e816d66e7358bc0fc6347aff3ae0596a1432e8bfbb707b150。正式ZIP137149949字节，SHA-256：28cf5f47498d967a1eda3744d86c086963cb98d036437b7d5b680ea793bf077f。发布后已无登录完整下载，摘要与本地已检查ZIP相同。

## 接续

代码、生成原图、运行资源、构建脚本和证据已推送。本次创建的remake-dev/final/candidate/release、interaction、临时图像导出及下载核对目录已清理，保留原图、运行资产和Git中的证据；未触及用户Windows或其他工程。按[Windows说明](pineapple-windows.md)下载并完整解压，运行pineapple-update.cmd；目标为当前用户的AppData/Local/菠萝之王，配置仍在原AppData/Roaming/com.maodie.personal-proxy。

这次范围是既有家门口五景，不将355处世界规划说成全部可玩。下一步是用户本机安装、实际手感与视觉反馈。尚未进行个人模型真实调用、本机桌面合成及低内存规格验收。已有小限制和测量口径见验收页；不为凑大地图而重新扩展本轮范围。
