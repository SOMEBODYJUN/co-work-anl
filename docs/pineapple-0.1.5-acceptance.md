# 菠萝之王 0.1.5 · 验收范围与结果

**当前状态：Windows 原生构建、32 项 Rust 与74项前端测试、安装、界面和升级验收全部通过。**

候选源码：[3c7cc1ab0](https://github.com/SOMEBODYJUN/co-work-anl/commit/3c7cc1ab0dc0e462754a93a96de27fc5e75275d8)。[Windows 原生构建与安装验收](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53001950034)。这份记录不代表已连接或更新用户自己的 Windows。

## 已完成的源码检查

| 范围 | 实际结果 |
| --- | --- |
| 定制来源 | 固定上游 `4ce34b1` 加本仓库完整补丁和资源；重新准备的源码及覆盖资源逐文件一致 |
| 素材 | 三种皮肤、249 张 512×512 8-bit RGBA PNG、15 片段/皮肤；资源、端点、独立左右引用、地线及像素网格检查 5 项通过 |
| 前端 | 完整集成 74 项测试、类型检查、零警告 lint 和生产构建通过 |
| 原生协议 | 专业及独立代理通过 32 项本地 Rust 模拟测试；Windows GNU 的生产和测试源码按锁文件检查通过 |
| 独立动作复核 | 双方向、边界转身、起坐/起卧、随机时间预算、拖动/切肤打断、分段步距及冷图片加载保护通过模拟窗口检查 |
| 独立聊天复核 | 错误 MIME、think 拆分、全文去重、正常 EOF、空正文、取消/超时/刷新、账号归属、配额故障及历史截断检查通过 |

坐、走、睡等六个行为保持；左行有单独素材，转向通过真实姿态连接。写实坐/站/半卧鼻宽约22源像素、眼距约38；插画卧姿同样重新定标。详细坐标与换爪估计见 [素材记录](pineapple-motion-art.md)。不是对细碎毛斑、每次显示刷新或所有支撑点作完全精确的三维保证。

## Windows 验收

运行 `53001950034` 已成功完成以下实际检查：

- MSVC 编译、NSIS 与真实 Windows Rust `--release --lib` 单元测试。
- 已安装程序中三套皮肤、双方向及八条有向连接；249 张资源均进入生产前端，安装页面抽取帧摘要与正式源码匹配，无窗口边框，页面背景透明，聊天/设置窗口正常。
- 设置切换两种 Provider 后保留草稿和原接口；太极隐藏密钥，原生 release 接受指定回环 HTTP、65536 tokens 和一小时上限，拒绝越界或远端 HTTP。
- 第二次启动及两次并发冷启动保留单个桌宠进程。
- 中文含空格下载路径、更新脚本摘要、安装器摘要、配置保留、旧产品名迁移、0.1.2/0.1.3/0.1.4 升级与 0.1.5 重装。

升级使用同一新程序重打包旧产品名/版本的隔离 NSIS 夹具，验证注册项和配置保存机制，不声称在用户的真实旧猫数据上操作过。

生成安装器 `菠萝之王_0.1.5_x64-setup.exe`，SHA-256：`7b5ed71fcd08b67a030f072c970753ca6bbdc1373ac305cc9b4a5438ade43232`。主代理下载后复核安装器摘要、脚本摘要、六件交付文件，并独立查看截图。Windows 检出源脚本为 CRLF；规范化换行后与仓库脚本一致，命令入口固定校验交付脚本的实际字节摘要。

[安装包产物](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53001950034/artifacts/18345123170) · [27 张已安装程序截图](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53001950034/artifacts/18345836556)

![已安装的三套形象、左右耳色与卧姿](../artwork/pineapple/windows-0.1.5.png)

## 本人电脑仍需核实

- Chrome Default 的真实版本、当前站点 userStore、Windows 系统凭据服务与站点当前协议一起完成“测试连接”和一轮普通聊天。
- 本机桌面合成、物理拖动、跨显示器 DPI、原设置与真实旧版迁移结果。
- 现有 TaijiBridge、隧道或自启未被本轮停止/更改。确认新版原生连接后再按其实际归属清理。

本轮未用附件 JWT 或本人模型请求真实网站，CI 只使用合成存储和模拟服务。安装路径与 identifier 继续为 `%LOCALAPPDATA%\菠萝之王\maodie-desktop-pet.exe`、`com.maodie.personal-proxy`；OpenAI 原配置、密钥引用和历史保留，太极旧会话不自动重新绑定到另一账号。

## 正式交付

[pineapple-king-windows-x64.zip](https://github.com/SOMEBODYJUN/co-work-anl/releases/download/pineapple-king-v0.1.5/pineapple-king-windows-x64.zip) · [摘要文件](https://github.com/SOMEBODYJUN/co-work-anl/releases/download/pineapple-king-v0.1.5/pineapple-king-windows-x64.zip.sha256) · [发行页](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/pineapple-king-v0.1.5)

- ZIP 28,337,888 字节，SHA-256 `a53f93584314c7dcbd8f86b29b0e18965d7ffd9bd76d1605c0ca38f782a550fb`，共六件文件，ZIP CRC 完整。
- 发行标签 `pineapple-king-v0.1.5` 指向 `0559b6aa075a4c85e15f95c2858d9a1d1bd5d112`；与 CI 候选的实现和构建输入一致，仅验收记录和最终说明更新。未把本发行标为全仓 Latest。
- 安装器、入口与固定摘要脚本保持 CI 通过的原字节；ZIP 中只将中文说明改为验收后的版本。
- GitHub 服务器摘要一致，另经不带登录凭据的 HTTP 200 完整读取核对大小与 SHA-256。用户不需要取得源码或本地编译，完整解压后双击命令入口。
