# 菠萝之王0.4.0：重做与验收

状态：已发布，临时Windows安装、界面与完整升级矩阵通过。用户Windows未连接，未替换其电脑旧版；用户未对本版实际画面作最终评价。

## 输入与制作

运行安装器源码[8c37531](https://github.com/SOMEBODYJUN/co-work-anl/commit/8c37531e4adfeceda2a4aab73190be6568d6a607)，成功复验head为7f69738。按指定上游4ce34b1及本仓库maodie、neighborhood两层补丁装配，保留定制聊天、流式、两类Provider、经典地图、三种桌宠皮肤和旧存档，identifier仍为com.maodie.personal-proxy，版本0.4.0。

R31认可的10张图板为美术基准。新生产94张原图（角色70、场景物件24）、1497个帧条目、304组动作，PNG原图直接供游戏矩形采样。八向分别作画并校正西北近耳，衣装使用完整姿势；1536×1026直接Canvas2D，限4项载入，只预载当前衣装；掌心、项圈、工具与家具按源锚对接，真实接近后才操作。

出图通道是image_gen，未提供可核验的底层模型名/版本，不能确认用户指定的Sunbrust 2.6。GPT-6.3 Astra ultra负责分工、工程及检查。

## 检查结果

严格新装配通过生产构建、222项前端测试、lint及17项独立发行核对，Windows通过42项Rust测试。前端App-97HTpe8t.js SHA-256：e26ecbc2a9a75e09563fe7540a31b21bc368b37c81aef59d62764318e6091322。生产atlas SHA-256：1b1962d5b7cdacfb8226328fb1fb2ad09690f1691c45e4b80cc55ffb218dff0f。

[浏览器证据](../artwork/pineapple/neighborhood-0.4.0-preview/browser/README.md)为76张实际游戏原始截图，含主线90次/7次读回、衣装63次/4次读回、夜间2次、纯鼠标10次与可见目标接触10次。样例初始存档独立；其后普通输入，不注入运行状态。浏览器失焦专项合成blur/focus，不冒充系统原生失焦。

[构图审查](../artwork/pineapple/neighborhood-0.4.0-preview/art-review/README.md)另含27张静态测试存档取景，7张最终复拍与20张较早候选标出来源，不当连续游玩证据。

[Windows原生证据](../artwork/pineapple/neighborhood-0.4.0-preview/windows/README.md)来自成功[流水线53179181364](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53179181364)，90张PNG与3份报告原样存档，SHA见该目录evidence.json。实际安装版通过三皮肤、原聊天与设置、经典地图、五景主线90次/7次读回、衣装63次/4次读回、22时休息至6时、窗口保存重开、活动世界更新前保存退出、二次图标和并发冷启动单应用主进程。聊天只检查入口、缺凭据恢复及独立Provider设置，不声称真实账户/付费接口成功。

## 升级与重装

最终job164678718917日志第276行明确复用53175185310@8c37531的NSIS，九次安装器摘要相同。前一轮已通过旧名称圆头耄耋0.1.1迁移，其升级矩阵仅因480秒测试限时失败。本轮临时旧版NSIS样本取消重复压缩、时限20分钟；生产安装器字节保持不变，完整重跑界面与全部矩阵。

| 安装注册版本 | 到0.4.0结果 | 成功日志行 |
| --- | --- | --- |
| 0.1.2 | 通过 | 2601 |
| 0.1.3 | 通过 | 2617 |
| 0.1.4 | 通过 | 2633 |
| 0.1.5 | 通过 | 2649 |
| 0.2.0（应用运行中） | 通过 | 2666 |
| 0.3.0 | 通过 | 2682 |
| 0.4.0重装 | 通过 | 2688 |

每项核对卸载注册版本、配置目录、嵌套配置、原聊天地址与模型、像素皮肤和世界存档摘要。样本使用同一候选EXE与旧版本NSIS配方/注册项，不等同逐份取回历史EXE实测。原始job日志2788行，SHA-256：4f08d4c1411a64ca27e2b543f1bdff546fc8f47e533f0bed6f1b95732270436b。根负责人独立查看本轮五景、扣绳及夜间实际图，并与前轮同字节安装器截图复核。

## 发布与摘要

[正式发行](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/pineapple-king-v0.4.0)提供ZIP和摘要，目标为%LOCALAPPDATA%/菠萝之王。完整解压后运行pineapple-update.cmd；原配置不删除。

| 文件 | 字节 | SHA-256 |
| --- | --- | --- |
| 菠萝之王_0.4.0_x64-setup.exe | 137111033 | 0941a735b30b4b1e816d66e7358bc0fc6347aff3ae0596a1432e8bfbb707b150 |
| pineapple-king-windows-x64.zip | 137149949 | 28cf5f47498d967a1eda3744d86c086963cb98d036437b7d5b680ea793bf077f |

ZIP完整性、内部安装器摘要、启动入口对PowerShell脚本的摘要锁定及GitHub上传摘要均通过。发布后无登录完整下载137149949字节，摘要与本地ZIP相同；见windows/public-download-verification.json与release-verification.json。

## 观察边界

画面有逐格斑点与衣褶细微变化；住宅门前人物和菠萝可能短时叠身，柜操作触及柜体上沿，不声称每次抓住外侧门钮。人的外貌与住宅为通用设计，未按个人住宅测绘。测试通过不替代用户对美术、动作和手感的判断。

共享Linux主机1000×680各景80个rAF样本均值46.6–60Hz，小径/拱廊有偶发长间隔。Windows10.0.26100、EPYC7763主机为1000×680窗口、1536×1026画布，120个rAF样本P50约15.6ms/P95约15.7ms；这都是回调间隔，不是显示器实际帧率或用户机器性能承诺。

Windows报告中主进程privateBytes约217–462MiB，主进程与WebView子进程工作集相加约0.71–1.53GiB。相加含共享页，不等于独占内存；原值见world-native-report.json。高细节原图有内存成本，本版未进行低内存规格验收。

个人电脑未安装，未检查其桌面合成、驱动、实际旧进程/卸载项与账户配置，未真实调用个人模型服务。本机下一步按[Windows指南](pineapple-windows.md)安装并游玩；发行范围仍为家门口五景。
