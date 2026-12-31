// Modified for the Windows workstation edition. See NOTICE.md.
import {
  ArrowUpRight,
  ChevronDown,
  ChevronRight,
  Cloud,
  FileText,
  Globe,
  Monitor,
  Terminal,
} from "lucide-react";
import { useEffect, useState } from "react";
import { openUrl } from "@tauri-apps/plugin-opener";
import { api } from "@/lib/invoke";
import { isDesktop, transport } from "@/lib/transport";
import { type Installations, type Tool } from "@/lib/open-tools";
import { toast } from "@/stores/toast-store";
import { methodLabel } from "@/lib/purpose";

async function visit(url: string) {
  if (!url.startsWith("https://")) return;
  if (isDesktop()) await openUrl(url);
  else window.open(url, "_blank", "noopener,noreferrer");
}

export function useInstallations() {
  const [info, setInfo] = useState<Installations>({});
  useEffect(() => {
    if (!isDesktop()) return;
    const update = () =>
      transport<Installations>("tool_inventory")
        .then(setInfo)
        .catch((e) => toast.error(String(e)));
    update();
    window.addEventListener("focus", update);
    return () => window.removeEventListener("focus", update);
  }, []);
  return info;
}

export function ToolRows({
  rows,
  inventory,
  compact,
}: {
  rows: Tool[];
  inventory: Installations;
  compact: boolean;
}) {
  const [detail, setDetail] = useState("");
  const [help, setHelp] = useState("");
  const [preview, setPreview] = useState<{ id: string; text: string } | null>(
    null,
  );
  useEffect(() => setPreview(null), [detail]);
  const [pending, setPending] = useState("");
  const [all, setAll] = useState(false);
  const visible = compact && !all ? rows.slice(0, 4) : rows;
  if (!rows.length) return null;
  const launch = async (row: Tool, action = "open") => {
    if (row.type === "云服务") {
      await visit(row.source);
      return;
    }
    if (row.path) {
      setDetail(detail === row.id ? "" : row.id);
      return;
    }
    if (pending) return;
    setPending(row.id);
    try {
      const result = await transport<string>("launch_tool", {
        id: row.id,
        action,
      });
      if (row.type === "CLI") {
        setDetail(row.id);
        setHelp(result);
      }
      if (row.type === "工作站")
        toast.info(action === "stop" ? "停止操作已完成" : "已提交启动请求");
    } catch (e) {
      toast.error(String(e));
    } finally {
      setPending("");
    }
  };
  return (
    <section
      className="mb-4 overflow-hidden rounded-xl border border-border bg-card shadow-sm"
      aria-label="直接使用"
    >
      {visible.map((row) => {
        const entry = inventory[row.id];
        const web = row.type === "云服务",
          reference = Boolean(row.path),
          ready = web || reference || entry?.ready;
        const expanded = detail === row.id;
        const Icon = web
          ? Cloud
          : reference
            ? FileText
            : row.type === "工作站"
              ? Globe
              : row.type === "CLI"
                ? Terminal
                : Monitor;
        const action = reference
          ? "查看"
          : !ready
            ? "检查位置"
            : row.type === "工作站"
              ? "按需打开"
              : row.type === "CLI"
                ? "运行帮助"
                : "打开";
        const title = methodLabel(row)[0] || row.title;
        return (
          <div key={row.id} className="border-b border-border last:border-none">
            <div className="flex items-center gap-3 px-3 py-2 hover:bg-muted/40">
              <button
                className="group flex min-w-0 flex-1 items-center gap-3 text-left"
                aria-label={action + " " + row.name}
                onClick={() =>
                  ready
                    ? void launch(row).catch((e) => toast.error(String(e)))
                    : setDetail(expanded ? "" : row.id)
                }
              >
                <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-md bg-primary/10 text-primary">
                  <Icon size={15} />
                </span>
                <span className="min-w-0 flex-1">
                  <span className="text-sm font-medium group-hover:text-primary">
                    {title}
                  </span>
                  <span className="ml-2 text-xs text-muted-foreground">
                    {row.name}
                  </span>
                </span>
                <span className="w-20 text-xs text-muted-foreground">
                  {row.type}
                </span>
                <span className="w-20 text-xs text-muted-foreground">
                  {methodLabel(row)[1] || row.purpose}
                </span>
                <span className="flex w-20 items-center justify-end gap-1 text-xs font-medium text-primary">
                  {pending === row.id ? "处理中…" : action}
                  {web && <ArrowUpRight size={13} />}
                </span>
              </button>
              <button
                aria-label={"详情 " + row.name}
                aria-expanded={expanded}
                className="rounded-md p-1 text-muted-foreground hover:bg-muted"
                onClick={() => {
                  setHelp("");
                  setDetail(expanded ? "" : row.id);
                }}
              >
                {expanded ? (
                  <ChevronDown size={15} />
                ) : (
                  <ChevronRight size={15} />
                )}
              </button>
            </div>
            {expanded && (
              <div className="space-y-1.5 bg-muted/30 px-14 py-3 text-xs leading-5 text-muted-foreground">
                <p>{row.access}</p>
                <p className="break-all">
                  {web
                    ? "在线服务 · 登录与额度请在官网核对"
                    : reference
                      ? "Antigravity · 发现配置，加载与授权请在宿主核对"
                      : !isDesktop()
                        ? "桌面版检查可执行文件并启动"
                        : ready
                          ? row.type === "工作站"
                            ? "已配置按需启动入口"
                            : "已找到启动目标"
                          : "未找到有效的安装位置，请重新执行本机装配"}
                  {entry?.version && " · " + entry.version}
                  {(entry?.path || row.path) &&
                    " · " + (row.path || entry?.path)}
                </p>
                {row.command && (
                  <code className="block select-all break-all">
                    {row.type === "CLI"
                      ? `& '${(entry?.path || row.name).replaceAll("'", "''")}' ${row.command}`
                      : row.command}
                  </code>
                )}
                <div className="flex gap-5">
                  {row.source.startsWith("https://") && (
                    <button
                      className="text-primary hover:underline"
                      onClick={() =>
                        visit(row.source).catch((e) => toast.error(String(e)))
                      }
                    >
                      {web ? "官网" : "来源与更新"} ↗
                    </button>
                  )}
                  {isDesktop() && row.type === "skill" && row.path && (
                    <button
                      className="text-primary hover:underline"
                      aria-label={"预览原文 " + row.name}
                      onClick={async () => {
                        if (preview?.id === row.id) {
                          setPreview(null);
                          return;
                        }
                        try {
                          const text = await transport<string>(
                            "preview_antigravity_skill",
                            { id: row.id },
                          );
                          setPreview({ id: row.id, text });
                        } catch (error) {
                          toast.error(String(error));
                        }
                      }}
                    >
                      {preview?.id === row.id ? "收起原文" : "预览原文"}
                    </button>
                  )}
                  {isDesktop() && row.path && (
                    <button
                      className="text-primary hover:underline"
                      onClick={() =>
                        api
                          .revealInFileManager(row.path!)
                          .catch((e) => toast.error(String(e)))
                      }
                    >
                      定位原文件
                    </button>
                  )}
                  {row.type === "工作站" && ready && (
                    <button
                      className="text-primary hover:underline"
                      disabled={!!pending}
                      onClick={() => launch(row, "stop")}
                    >
                      停止本机服务
                    </button>
                  )}
                </div>
                {preview?.id === row.id && (
                  <pre
                    aria-label="技能原文"
                    className="max-h-64 select-text overflow-auto whitespace-pre-wrap break-words rounded-md border border-border bg-card p-3 text-foreground"
                  >
                    {preview.text}
                  </pre>
                )}
                {row.type === "CLI" && help && (
                  <pre className="max-h-64 overflow-auto text-[11px]">
                    {help}
                  </pre>
                )}
              </div>
            )}
          </div>
        );
      })}
      {compact && rows.length > 4 && (
        <button
          className="flex w-full items-center justify-center gap-1 py-2 text-xs text-muted-foreground hover:bg-muted"
          onClick={() => setAll(!all)}
        >
          <ChevronDown size={14} className={all ? "rotate-180" : ""} />
          {all ? "收起" : "展开其余 " + (rows.length - 4) + " 项"}
        </button>
      )}
    </section>
  );
}
