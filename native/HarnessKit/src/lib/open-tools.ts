// Modified for the Windows workstation edition. See NOTICE.md.
// Launch targets are not deployable extensions. Only compiled destinations are accepted.
import methodLock from "../../../../delivery/professional.json";
export const surfaces = ["桌面应用", "工作站", "云服务", "工作流"] as const;
export type Surface = (typeof surfaces)[number];
export type Tool = {
  id: string;
  name: string;
  title: string;
  type: Surface | "CLI" | "plugin" | "skill";
  purpose: string;
  access: string;
  source: string;
  alias?: string;
  command?: string;
  path?: string;
  scope?: string;
};
export type Detection = { path: string; version: string; ready: boolean };
export type Installations = Record<string, Detection>;
// Installation metadata is labeled as the suite pin, never a claim about
// the current file contents or the version enabled inside a running agent.
export function describeReference(row: Tool): Tool {
  if (row.type !== "skill" || !row.path) return row;
  const path = row.path.replaceAll("\\", "/").split("/");
  const pos = path.lastIndexOf("upstream");
  if (pos < 0) return row;
  const source = methodLock.sources.find((s) => s.id === path[pos + 1]);
  const rel = path.slice(pos + 2, -1).join("/") || ".";
  if (
    !source?.skills.some(
      (s) => s.selected && s.path === rel && s.name === row.name,
    )
  )
    return row;
  return {
    ...row,
    source: source.repo,
    access: `${source.title} · ${source.repo.slice(19)} · 套件锁定 ${source.commit.slice(0, 9)}。 ${row.access}`,
  };
}
const app = (
  id: string,
  name: string,
  title: string,
  type: Tool["type"],
  purpose: string,
  access: string,
  source: string,
  alias = "",
  command = "",
): Tool => ({ id, name, title, type, purpose, access, source, alias, command });
export const tools: Tool[] = [
  app(
    "gopeed",
    "Gopeed",
    "下载文件",
    "桌面应用",
    "文件设备",
    "网络、所选保存目录",
    "https://github.com/GopeedLab/gopeed/releases",
    "下载器 暂停 续传",
  ),
  app(
    "localsend",
    "LocalSend",
    "跨设备传文件",
    "桌面应用",
    "文件设备",
    "局域网、所选收发文件",
    "https://github.com/localsend/localsend/releases",
    "手机 电脑 传输 照片",
  ),
  app(
    "scrcpy",
    "scrcpy",
    "手机投屏",
    "桌面应用",
    "文件设备",
    "通过 ADB 投屏并操控自己的 Android 手机。连接设备后，在手机上核对并允许本机 USB 调试。",
    "https://github.com/Genymobile/scrcpy/releases",
    "安卓 Android 手机 屏幕 镜像 投射 控制 USB 无线 ADB",
  ),
  app(
    "syncclipboard",
    "SyncClipboard",
    "同步剪贴板",
    "桌面应用",
    "文件设备",
    "剪贴板、已配对设备与自选服务",
    "https://github.com/Jeric-X/SyncClipboard/releases",
    "复制 粘贴 手机",
  ),
  app(
    "everything",
    "Everything",
    "查找本机文件",
    "桌面应用",
    "文件设备",
    "本机文件名索引",
    "https://www.voidtools.com/downloads/",
    "搜索 文件名",
  ),
  app(
    "obsidian",
    "Obsidian",
    "打开笔记库",
    "桌面应用",
    "笔记阅读",
    "使用原有笔记库和插件",
    "https://obsidian.md/download",
    "双链 笔记 知识库",
  ),
  app(
    "hermes",
    "Hermes",
    "本地管家",
    "桌面应用",
    "生活事务",
    "由客户端管理模型与工具授权",
    "https://github.com/NousResearch/hermes-agent",
    "贾维斯 助手",
  ),
  app(
    "pdf4qt",
    "PDF4QT",
    "阅读与批注 PDF",
    "桌面应用",
    "文档办公",
    "本机文档。仅处理自己打开的文件",
    "https://github.com/JakubMelka/PDF4QT",
    "扫描件 PDF 阅读",
  ),
  app(
    "officecli",
    "OfficeCLI",
    "处理 Office 文件",
    "CLI",
    "文档办公",
    "本机 Word、Excel 和 PowerPoint 文件",
    "https://github.com/iOfficeAI/OfficeCLI",
    "文档 表格 演示",
  ),
  app(
    "pandoc",
    "Pandoc",
    "转换文档格式",
    "CLI",
    "文档办公",
    "本机选定的输入与输出文件",
    "https://pandoc.org/",
    "格式转换 Markdown",
  ),
  app(
    "monica",
    "Monica",
    "管理联系人与档案",
    "工作站",
    "生活事务",
    "本机服务、个人档案库。需要登录",
    "https://github.com/monicahq/monica",
  ),
  app(
    "bookkeeping",
    "Bookkeeping",
    "记录与核对账单",
    "工作站",
    "生活事务",
    "本机账本。仅导入自己选定的文件",
    "https://github.com/bingchuH/Bookkeeping",
    "财务 记账",
  ),
  app(
    "trendradar",
    "TrendRadar + RSSHub",
    "阅读订阅与日报",
    "工作站",
    "笔记阅读",
    "读取已选订阅源，报告保存在本机",
    "https://github.com/sansan0/TrendRadar",
    "新闻 信息 晨报",
  ),
  app(
    "ocr",
    "Texo",
    "识别数学公式",
    "工作站",
    "学习科研",
    "从选定区域或图片提取公式，核对后再引用",
    "https://github.com/alephpi/Texo-web",
    "手写 公式 LaTeX",
  ),
  app(
    "pygwalker",
    "PyGWalker",
    "探索数据表",
    "工作站",
    "学习科研",
    "读取选定的数据文件",
    "https://github.com/Kanaries/pygwalker",
    "交互 可视化 量化",
  ),
  app(
    "art",
    "Shotcut",
    "合成与导出影片",
    "工作站",
    "设计创作",
    "使用已获授权的本地素材",
    "https://github.com/mltframework/shotcut",
    "后期 剪辑 视频",
  ),
  app(
    "flow",
    "Google Flow",
    "创作画面与短片",
    "云服务",
    "设计创作",
    "使用本人账户。生成前在 Flow 核对积分",
    "https://flow.google.com/",
    "艺术 视频 电影 分镜",
  ),
  app(
    "notebooklm",
    "Gemini Notebook · NotebookLM",
    "对照教材与论文",
    "云服务",
    "笔记阅读",
    "登录后只添加已获授权的材料",
    "https://notebook.google.com/",
    "学习 科研 阅读",
  ),
  app(
    "colab",
    "Google Colab CLI",
    "查看云端笔记本命令",
    "CLI",
    "学习科研",
    "本机命令说明。实际使用须登录，并在运行前核对计算单元",
    "https://github.com/googlecolab/google-colab-cli",
    "实验 Python 远程 算力",
  ),
  app(
    "colab-web",
    "Google Colab",
    "运行云端笔记本",
    "云服务",
    "学习科研",
    "在运行时核对计算单元和资源类型",
    "https://colab.research.google.com/",
    "实验 Python 算力 量化",
  ),
  app(
    "drive",
    "Google Drive",
    "管理云端文件",
    "云服务",
    "文件设备",
    "按本人账户及文件共享权限访问",
    "https://drive.google.com/",
    "网盘 同步",
  ),
  app(
    "calendar",
    "Google Calendar",
    "查看日程",
    "云服务",
    "生活事务",
    "使用本人日历与共享设置",
    "https://calendar.google.com/",
    "日历 计划",
  ),
  app(
    "tasks",
    "Google Tasks",
    "整理待办",
    "云服务",
    "生活事务",
    "本人登录后查看或编辑任务",
    "https://tasks.google.com/",
    "任务 提醒",
  ),
  app(
    "gemini",
    "Google Gemini",
    "使用云端助手",
    "云服务",
    "生活事务",
    "登录后核对账户和已连接的服务",
    "https://gemini.google.com/app",
    "个人智能 云端 代理",
  ),
  app(
    "one",
    "Google One",
    "核对订阅与存储空间",
    "云服务",
    "生活事务",
    "本人登录后核对权益，不自动更改套餐",
    "https://one.google.com/",
    "额度 权益 订阅",
  ),
  app(
    "es",
    "ES",
    "按文件名检索",
    "CLI",
    "文件设备",
    "本机 Everything 索引",
    "https://www.voidtools.com/support/everything/command_line_interface/",
    "搜索",
    "-help",
  ),
  app(
    "ripgrep",
    "ripgrep",
    "搜索文件正文",
    "CLI",
    "文件设备",
    "搜索指定目录内的文本",
    "https://github.com/BurntSushi/ripgrep/releases",
    "搜索 rg",
    "--help",
  ),
  app(
    "rclone",
    "Rclone",
    "查看云盘传输用法",
    "CLI",
    "文件设备",
    "显示命令帮助。传输需另行授权",
    "https://rclone.org/commands/",
    "同步 备份",
    "help",
  ),
];
