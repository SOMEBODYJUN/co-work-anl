# 菠萝之王 0.1.3 · Windows x64 更新

0.1.3 修正了行走动画从末帧回到首帧时后腿忽明忽暗的问题。沿用原有的流式聊天、系统凭据服务和配置标识 `com.maodie.personal-proxy`。

可直接从菠萝之王 0.1.2 升级，也支持从圆头耄耋 0.1.1 迁移、首次安装和重装 0.1.3。无需手动卸载。请先在旧桌宠的托盘菜单点“退出”。若进程仍在，脚本会尝试正常关闭，最多等 60 秒，超时停止安装。

## 安装本分支的构建包

完整解压 `pineapple-king-windows-x64.zip`，以当前 Windows 用户双击 `pineapple-update.cmd`。出现“已核对新版安装、卸载项及单个运行进程”后检查桌面上的菠萝。不要直接双击安装包跨产品名升级，否则可能留下旧卸载项。

下载入口为 [Pineapple King Windows](https://github.com/SOMEBODYJUN/co-work-anl/actions/workflows/pineapple-windows.yml?query=branch%3Awork%2Fai-workstation) 的成功运行。请只使用指定仓库提供的包，安装前可用下方命令核对安装包 SHA-256 与该次运行摘要。命令文件会验证同目录更新脚本的 SHA-256，仅对验证通过的 `pineapple-windows.ps1` 移除下载区域标记。RemoteSigned 只对这一次 PowerShell 进程生效，电脑上的策略保持原样。

```powershell
Get-FileHash .\*-setup.exe -Algorithm SHA256
```

脚本检查包名、版本、摘要及当前用户下的安装记录。菠萝之王 0.1.2 由新版安装包原位升级。若仍装有圆头耄耋 0.1.1，脚本会先核实其位于 `%LOCALAPPDATA%\圆头耄耋`，程序和卸载器均存在，且安装目录与这两个文件都没有指向其他位置，再调用已登记的旧版卸载器静默卸载。

安装完成后，脚本核对圆头耄耋的程序和卸载项已移除，菠萝之王 0.1.3 的卸载项、程序和卸载器齐全，并且仅一个 maodie-desktop-pet.exe 正在运行，来源为 `%LOCALAPPDATA%\菠萝之王`。

## 从完整工作站源码构建并更新

将本分支解压至新的目录，在含 scripts 的仓库根目录用 64 位 PowerShell 运行下列命令。需要 Git、Python 3.10+、Node.js 22.12+、pnpm 10、Rust、MSVC C++ 工具链、Windows SDK 与 WebView2。若 Python 不在 PATH，将参数换成其绝对路径。

```powershell
.\scripts\pineapple-windows.ps1 -Build -Python 'C:\Python314\python.exe'
```

无需执行工作站初始化。脚本在 `D:\maodie-dog-build` 下生成独立的随机子目录，调用 `integrations/prepare.py maodie --dest <子目录> --build native`。配方取锁定上游 4ce34b1，应用工作站补丁和狗的资源，再运行锁定依赖安装及 pnpm tauri build。安装包路径为子目录下的 `maodie\src-tauri\target\release\bundle\nsis`。构建失败时不会卸载旧版。

## 保护数据与恢复

旧版退出后，脚本在内存中暂存 `%APPDATA%\com.maodie.personal-proxy` 下的完整目录和文件，不向 Git 或 CI 写入个人资料。安装器不会收到删除应用数据的参数。安装过程结束时即使发生错误也会尝试补回缺失文件，并比对原有文件内容。遇到被并发修改的文件会保留当前内容并报告冲突。不会重写系统凭据。

若旧版卸载完成后安装失败，保留报错指明的安装包。排除权限、磁盘或 WebView2 问题后可重新执行更新脚本。若首次安装中断导致新程序存在但未登记，确认旧版已移除后，运行保留的安装包完成修复。若脚本提示非预期安装路径、同名进程或卸载记录，应先核对其来源，不要手工删除配置或注册表。

## 本机验收与清理

1. 检查桌宠周围透出桌面、没有标题栏或矩形底色，拖到另一位置后松手，确认不会卡在拖动状态。
2. 在设置的“关于”中确认版本为 0.1.3。开启随机行为，观察坐姿、行走与睡眠。连续看几轮行走，检查后腿在步伐衔接时是否闪烁。轻点触发抚摸，长按半秒以上原地松手触发开心。将短叫概率暂调到 100% 并保存，再轻点检查短叫动作，测完恢复原值。
3. 右击打开“菠萝之王”对话框，检查设置中的原接口与模型。若已有可用服务，可用非敏感文字确认流式回复与停止，调用可能计费。
4. 在系统“已安装的应用”中检查仅剩“菠萝之王”，任务管理器中只运行一个桌宠。若用本地构建，核对以上项目后输入 OK 清理本次生成的子目录，包括里面的安装包。仅当 `D:\maodie-dog-build` 是本次创建且已为空时，脚本才会一并移除它。尚未通过验收时按回车保留现场。

CI 随安装包提供独立的 `pineapple-king-windows-screenshots` 截图产物。只在 GitHub 托管的临时 Windows 环境使用测试配置并采集已安装程序的 WebView2 页面。此检查不接入个人模型，不能替代用户机器的桌面合成、拖动、原配置与旧版迁移验收。
