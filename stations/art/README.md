# 海风邮局 · 原生创作与剪辑工程

日常操作见[中文手册](../../docs/handbook/art.md)。本地工程使用标准 Shotcut MLT、SRT、UTF-8 CSV 以及可替换的 MP4。没有常驻网页服务。浏览器只由显式打开命令唤起，不读取账号、不远程点击、不代扣积分。安装包及对应源码见[固定清单](../../delivery/art.json)和[来源与许可](NOTICE.md)。

## 怎样从 Flow 获得可交接的单镜

- [Flow Sessions 创作者访谈](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-sessions-artists-lessons/)中 Charline Prat 与 COMBO 围绕真实衣物准备了视觉参考库。这里把可稳定复用的轮廓、材质、色样与每镜变化的动作分开。白礁港用 REF-C07 锁定厢体，镜头表决定运动与机位。对应[原生 Characters、收藏和下载](https://support.google.com/flow/answer/16935308?hl=en)、[视频参考和首尾帧](https://support.google.com/flow/answer/16353334?hl=en)。
- 剧本先看一个明确动作能否跨三镜成立。[Flow Agent](https://support.google.com/flow/answer/17093911?hl=en) 收项目指令，先出文字，批准最难单镜后再推进。能用[桌面多镜头预览](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/)时可直接按镜号做整段草剪和局部返修；经典模式用 [Scenebuilder](https://support.google.com/flow/answer/16935718?hl=en)。[Tools](https://support.google.com/flow/answer/17104535?hl=en) 也在 Flow 内，媒体生成计入 Flow 提示的消耗。未把其它模型服务或第三方工作台视作此订阅接口。
- [Jellyfish](https://github.com/Forget-C/Jellyfish) 的场景拆解、参考卡和候选比较很适合多集短剧。这里保留「先定参考，再比较同镜候选」的动作。其模型接入没有查到官方个人 Flow 积分结算依据。所查 [AI-Short-Drama-Studio](https://github.com/chiL314/AI-Short-Drama-Studio) 走 DashScope 与 Seedance 密钥。[GenMedia](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/blob/main/dotenv.template) 配置 Cloud 项目和 Veo 项目，[Cloud 计费](https://cloud.google.com/vertex-ai/generative-ai/pricing)不能折作 Flow 余额。[Genie](https://deepmind.google/models/genie/)偏可交互世界，未作为镜头生产依赖。
- [Remotion Studio](https://www.remotion.dev/docs/studio) 适合 React 驱动的程序化成片。这里优先人工修剪、逐句字幕、分轨配音和资源受限电脑的本地编辑。所选 [Shotcut 26.11.15](https://github.com/mltframework/shotcut/releases/tag/v26.11.15) 便携包已含剪辑界面、MLT、FFmpeg、ffprobe。借助 [MLT 项目注释规范](https://shotcut.org/notes/mltxml-annotations/)及同版源码中的 models/subtitlesmodel.cpp、models/markersmodel.cpp、qml/filters/subtitle，镜头、选片说明和 ZH 字幕都在原生对象中。画面内的字幕受原生滤镜控制，可再编辑。自动复看调用该包的 melt，无独立浏览器渲染依赖。

## 同一制作夹的脚本操作

Windows PowerShell 5.1 中从装配记录读取绝对解释器路径。装配已自动执行 install。默认目录可通过参数覆盖。本地 AI 和桌面快捷操作使用相同文件和命令。每次只把明确授权的一部片交给协作者。

~~~powershell
$paths = (Get-Content -LiteralPath "$env:LOCALAPPDATA\PersonalProxy\install.json" -Raw -Encoding UTF8 | ConvertFrom-Json).paths
$art = Join-Path $paths.Root 'stations\art\art.py'
$projects = Join-Path $paths.Personal 'Projects\Art'
$base = @('--assets',$paths.Payloads,'--packages',$paths.Packages,'--projects',$projects)
$film = Join-Path $projects '白礁港'
& $paths.Python -I -X utf8 $art plan @base --project $film --no-open
& $paths.Python -I -X utf8 $art edit @base --project $film
~~~

| 操作 | 结果 |
|---|---|
| install | 校验发行包，解包到专属目录，创建示例及快捷入口。重复装配不重置镜头表、原片或剪辑 |
| new --project 绝对新路径 | 新建独立制作夹。省略路径时按本地时间命名。项目可复制、改名，脚本相对当前制作夹定位 |
| plan | 读取 Flow.txt 和 board.csv，生成 production 下带时间的逐镜文本稿，选片前可执行 |
| ingest --shot S020 --source 绝对视频路径 | 只接收所选文件，按镜号和内容摘要命名。可取得时长时附四格 JPG。省略两项使用 Windows 原生列表和文件选择器 |
| build | 核对素材和镜长，生成下一版独立目录及无字幕镜头、IN/OUT、字幕、来源、镜头表，成功后打开剪辑 |
| render | 使用已保存的最新 cut.mlt 生成无声复看。有旧版时新增文件 |
| edit、folder、open、stop | 分别进入剪辑、进入制作夹、同时开 Flow 与后期、仅请求本便携实例正常关闭。浏览器不受 stop 控制 |
| location | 显示负责本项目的便携程序绝对路径 |

new、plan、ingest、build、render 和 folder 支持 --no-open。孤立解释器无需 pip。示例目录含四条已生成原片，平时不需 Node。收到 Flow 下载的视频后，推荐保留原件，分别登记来源和授权。不要将来历不明的外部 MLT 项目当作素材执行。只在可信的本地制作夹运行其快捷命令。

程序默认位于 D:\Tools\packages\Art。Windows 版 [MLT 的插件定位逻辑](https://github.com/mltframework/mlt/blob/2a51ed9cca0b7edca5f1c34749bad67b76b0051a/src/framework/mlt_factory.c)以窄字符读取进程所在路径。首轮 CI 在非中文系统上把中文程序目录读作问号，实际加载插件失败。自定义软件根含非 ASCII 字符时，仅便携二进制转置到 %LOCALAPPDATA%\PersonalProxy\shotcut-runtime-路径摘要。若用户应用数据目录也含非 ASCII，则该子目录置于 D:\Tools\packages\Art 下。配置与作品继续留在指定目录，无需调整系统语言、代码页或 PATH。

## 实测与复现

[原生编辑界面截图](../../docs/handbook/images/art-shotcut.png)显示 3 个时间线片段、3 条可编辑中文字幕，定位在 5.5 秒。使用的是官方 Linux 同版应用及隔离配置。远端无本机显示设备，通过仅测试使用的 Qt 通用插件在 offscreen 软件渲染下重发已初始化的场景图通知、打开字幕面板、定位并截窗。远端软件截窗不包含中央视频叠层，另从同一实例的 QVideoSink 直接保存[第 132 帧预览](../../docs/handbook/images/art-shotcut-preview.png)，可核对画面和字幕。测试插件不随产品发行。成片另用原生 MLT 离线渲染。

[两版成片对照](../../docs/handbook/images/art-versions.jpg)从 1.5、5.5、9.5 秒各抽一帧。首版三条 A，复查版更换 S020 为 B 并改第一句字幕。两次均为 288 帧，1280×720，24 fps，H.264，无音频流。[测量](https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/stations/art/proof/measurement.json)比较解码后 320×180 RGB 画面上 140 行的平均绝对差和 150–167 行的字幕区差。换镜前后主体差依次为 0、33.349、0。还实际校验两次解包保留修改、重号、出点越界、选片目录越界、中文空格路径及重复收取。以上属于本地后期证据，个人账号、地区、资金来源和积分扣减需在 [Flow 活动](https://support.google.com/flow/answer/16526234?hl=en) 另验。

维护时从发行元数据及 sha256sums.txt 双重核对同版实物，保留官方 Win ZIP、源码 TXZ 和测试平台二进制。[维护构建](https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/stations/art/bundle.py)用本版二进制实际组接、渲染、验像素、打包和解包后换镜回归。准备一个全新工作目录；第二次本地复现不要把测试输出指向正式发行目录。仅在维护者需要重制样片时，使用受控构建环境中的 Playwright、Chromium 运行以下命令，或参考 [Windows 目标平台测试](https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/.github/workflows/art.yml)。

~~~text
node stations/art/demo/capture.cjs originals <Shotcut内的ffmpeg> <Chromium可执行文件>
python stations/art/bundle.py --work <新工作目录> --assets <发行实物目录> --binary <同版Shotcut目录> --originals originals --release <官方版本元数据JSON> --checksums <官方sha256sums.txt>
~~~

正式切换版本前，检查上游 MLT 注释、字幕和媒体探测的兼容性，重跑包含实际桌面启动的测试，更新 VERSION、发行清单和维护说明。替换软件不动作品目录。Windows CI 会重制合成样片、校验 Win 包并在中文空格路径运行，结果以对应提交的 Actions 状态及实测产物为准。
