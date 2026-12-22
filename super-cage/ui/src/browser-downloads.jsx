import React, {
  useEffect,
  useId,
  useLayoutEffect,
  useRef,
  useState,
} from "react";
import { createPortal } from "react-dom";
import {
  ArrowDownToLine,
  File,
  FolderOpen,
  Save,
  X,
} from "lucide-react";
import { api, native, nativeAvailable } from "./api";
import {
  assertConnection,
  getClientContext,
  isRemoteClient,
  runtimeURL,
} from "./client-context.mjs";
import { desktopFilesPollDelay } from "./idle-poll.mjs";

export function useDownloadNotifications(
  downloads = [],
  onStatus,
  uploading = false,
  canPrompt = true,
) {
  const previous = useRef(new Map());
  const mountedAt = useRef(Date.now());
  const observed = useRef(new Set()),
    prompted = useRef(new Set()),
    pending = useRef(new Map()),
    queue = useRef(Promise.resolve());
  useEffect(() => {
    // A manual save from the desktop panel settles the same download that
    // would otherwise prompt when the user returns to the browser.
    const saved = ({ detail }) => {
      if (!detail?.id || !detail.path) return;
      pending.current.delete(detail.id);
      prompted.current.add(detail.id);
    };
    window.addEventListener("cage-download-saved", saved);
    return () => {
      pending.current.clear();
      window.removeEventListener("cage-download-saved", saved);
    };
  }, []);
  useEffect(() => {
    if (uploading || !canPrompt) pending.current.clear();
    for (const item of downloads) {
      const prior = previous.current.get(item.id);
      if (["downloading", "saving"].includes(item.state) || Date.parse(item.startedAt) >= mountedAt.current)
        observed.current.add(item.id);
      if (item.state === "failed" && prior?.state !== "failed" && (prior || observed.current.has(item.id)))
        onStatus(
          `“${item.name}”未能保存：${item.error || "请在下载列表中重试"}`,
        );
      if (
        item.target === "desktop" &&
        observed.current.has(item.id) &&
        previous.current.get(item.id)?.state !== item.state
      ) {
        if (item.state === "downloading")
          onStatus(`正在下载“${item.name}”，可在工具栏的“下载”中查看`);
        if (item.state === "saved")
          onStatus(`“${item.name}”已保存到下载暂存目录`);
      }
      if (item.openError && prior?.openError !== item.openError && (prior || observed.current.has(item.id)))
        onStatus(`“${item.name}”${item.openError}`);
      if (
        nativeAvailable() &&
        !uploading &&
        canPrompt &&
        observed.current.has(item.id) &&
        !prompted.current.has(item.id) &&
        !pending.current.has(item.id) &&
        (item.state === "saved" ||
          (item.target !== "desktop" &&
            item.state === "failed" &&
            item.retryable))
      ) {
        pending.current.set(item.id, item);
        queue.current = queue.current
          .then(() => {
            if (pending.current.get(item.id) !== item) return;
            pending.current.delete(item.id);
            prompted.current.add(item.id);
            return saveDownload(item, onStatus);
          })
          .catch((error) => onStatus(error.message));
      }
    }
    previous.current = new Map(downloads.map((item) => [item.id, { state: item.state, openError: item.openError }]));
  }, [downloads, uploading, canPrompt]);
}

// With the Cage window hidden nobody can answer a file request, and polling
// prevents the guest control SSH session from closing while idle. Pause while
// hidden and poll slowly when the Codex desktop app is closed, waking on show/open.
export function useDesktopFiles(ready, onStatus, desktopVisible, windowVisible = true) {
  const connection = getClientContext().connection_id;
  const windowShown = useRef(windowVisible);
  windowShown.current = windowVisible;
  const viewVisible = useRef(desktopVisible);
  viewVisible.current = desktopVisible;
  const wake = useRef(null);
  const pause = useRef(null);
  const uploaded = useRef(new Map());
  useEffect(() => {
    // A request raised while hidden or when opening the Codex desktop app wakes at once.
    if (windowVisible) wake.current?.();
    else pause.current?.();
  }, [windowVisible, desktopVisible]);
  const [files, setFiles] = useState({ uploads: [], downloads: [] });
  const status = useRef(onStatus);
  status.current = onStatus;
  useEffect(() => {
    if (!ready) {
      setFiles({ uploads: [], downloads: [] });
      return;
    }
    let disposed = false,
      timer,
      failures = 0;
    const handled = new Set();
    const processing = new Set();
    // Uploading the selected files and finishing the broker request are two
    // separate side effects. If the finish response is lost, retry only the
    // finish call. Reopening the native picker would duplicate the files in
    // the guest broker and can leave the request permanently busy.
    let polling = false;
    const poll = async () => {
      if (disposed || !windowShown.current) return;
      polling = true;
      try {
        const value = await api("/input/files/desktop/requests");
        failures = 0;
        if (!disposed)
          setFiles({
            uploads: value.uploads || [],
            downloads: value.downloads || [],
          });
        for (const request of value.uploads || []) {
          if (disposed || !viewVisible.current || !nativeAvailable()) break;
          if (request.directory || (request.kind && request.kind !== "chooser") || handled.has(request.id) || processing.has(request.id)) continue;
          processing.add(request.id);
          const body = { target: "desktop", id: request.id };
          let terminal = false;
          try {
            assertConnection(connection);
            let state = uploaded.current.get(request.id);
            if (!state) {
              const selection = await native("chooseUploadFiles", { multiple: request.multiple });
              assertConnection(connection);
              if (selection.canceled) {
                await api("/input/files/cancel", body);
                terminal = true;
              } else {
                await native("uploadHostFiles", { ...body, selection: selection.fileSelection });
                state = { uploaded: true };
                uploaded.current.set(request.id, state);
              }
            }
            if (!terminal) {
              assertConnection(connection);
              await api("/input/files/finish", body);
              terminal = true;
              uploaded.current.delete(request.id);
              status.current?.("所选文件已交给 Codex 桌面应用");
            }
          } catch (error) {
            // A definitive missing/closed request will not become valid on a
            // later poll. Transient failures remain owned by this hook and
            // can retry without selecting or uploading the source again.
            if (error.status === 404 || error.status === 409) {
              terminal = true;
              uploaded.current.delete(request.id);
            }
            if (!disposed) status.current?.(error.message);
          } finally {
            processing.delete(request.id);
            if (terminal) handled.add(request.id);
          }
        }
        for (const request of value.opens || []) {
          if (disposed || handled.has(request.id) || processing.has(request.id)) continue;
          processing.add(request.id);
          let terminal = false;
          if (request.expired) {
            status.current?.("本机文件打开请求已过期，请回到原应用重新打开文件");
            processing.delete(request.id);
            handled.add(request.id);
            continue;
          }
          try {
            assertConnection(connection);
            if (!nativeAvailable()) {
              await api("/input/files/desktop/open", {
                id: request.id,
                stage: "complete",
                error: "请在 Super Cage 的 Codex 桌面应用中打开文件",
              });
              throw new Error(
                "请在 Super Cage 的 Codex 桌面应用中打开文件，或从下载列表保存文件",
              );
            }
            await native("desktopFileAction", { id: request.id });
            terminal = true;
          } catch (error) {
            if (!disposed) status.current?.(error.message);
            if (error.status === 404 || error.status === 409) terminal = true;
          } finally {
            processing.delete(request.id);
            if (terminal) handled.add(request.id);
          }
        }
      } catch (error) {
        // Closing Desktop invalidates its outstanding file choosers.
        if (!disposed) {
          // Keep an outstanding chooser visible across a transient controller
          // failure. A 409 is the explicit close/invalidation response and is
          // the only failure that authorizes removing the request.
          if (error.status === 409) setFiles((previous) => ({ ...previous, uploads: [] }));
          if (failures === 0 && error.status !== 409)
            status.current?.(error.message);
          failures++;
        }
      }
      polling = false;
      const delay = desktopFilesPollDelay({
        failures,
        windowVisible: windowShown.current,
        desktopVisible: viewVisible.current,
      });
      if (!disposed && delay !== null) timer = setTimeout(poll, delay);
    };
    wake.current = () => {
      if (disposed || polling || !windowShown.current) return;
      clearTimeout(timer);
      void poll();
    };
    pause.current = () => {
      clearTimeout(timer);
    };
    if (windowShown.current) void poll();
    return () => {
      disposed = true;
      wake.current = null;
      pause.current = null;
      clearTimeout(timer);
    };
  }, [ready, connection]);
  return files;
}

async function saveDownload(item, onStatus) {
  if (!nativeAvailable()) {
    const link = document.createElement("a");
    link.href = runtimeURL(
      `/browser/files/downloads/${encodeURIComponent(item.id)}/content`,
    );
    link.download = item.name;
    link.click();
    return;
  }
  const result = await native("saveBrowserDownload", {
    id: item.id,
    name: item.name,
  });
  if (result?.warning) onStatus?.(result.warning);
  if (result?.path)
    window.dispatchEvent(
      new CustomEvent("cage-download-saved", { detail: { ...result, id: item.id } }),
    );
  return result;
}

export function BrowserDownloads({
  downloads = [],
  ready,
  onStatus,
  menu = false,
  desktop = false,
  anchorRef,
}) {
  const remote = isRemoteClient();
  const panelId = useId();
  const trigger = useRef(),
    panel = useRef();
  const [open, setOpen] = useState(false),
    [retrying, setRetrying] = useState("");
  const [saved, setSaved] = useState([]);
  const savedRequest = useRef(0);
  useLayoutEffect(() => {
    if (!open) return;
    const content = panel.current;
    if (!content) return;
    const anchor = anchorRef?.current || trigger.current;
    const restoreFocus = () => {
      setOpen(false);
      anchor?.focus();
    };
    const position = () => {
      const toolbar = anchor?.closest(".navigation-row, .desktop-workspace-commands");
      const bounds = toolbar?.getBoundingClientRect();
      const width = content.getBoundingClientRect().width;
      const top = Math.min(
        bounds ? bounds.bottom + 8 : 56,
        Math.max(12, window.innerHeight - 160),
      );
      content.style.top = `${top}px`;
      content.style.left = `${Math.max(12, Math.min((bounds?.right || window.innerWidth) - width - 12, window.innerWidth - width - 12))}px`;
      content.style.maxHeight = `${Math.max(0, window.innerHeight - top - 12)}px`;
    };
    position();
    content.querySelector("button")?.focus();
    const dismiss = (event) => {
      if (
        !content.contains(event.target) &&
        !anchor?.contains(event.target)
      )
        setOpen(false);
    };
    const key = (event) => {
      if (event.key !== "Escape") return;
      event.preventDefault();
      event.stopPropagation();
      restoreFocus();
    };
    document.addEventListener("pointerdown", dismiss);
    document.addEventListener("focusin", dismiss);
    document.addEventListener("keydown", key, true);
    document.addEventListener("cage-close-modal", restoreFocus);
    window.addEventListener("resize", position);
    return () => {
      document.removeEventListener("pointerdown", dismiss);
      document.removeEventListener("focusin", dismiss);
      document.removeEventListener("keydown", key, true);
      document.removeEventListener("cage-close-modal", restoreFocus);
      window.removeEventListener("resize", position);
    };
  }, [open, anchorRef]);
  useEffect(() => {
    const refresh = () => {
      // A Save As event can race the panel's initial read or another save.
      const generation = ++savedRequest.current;
      return api("/browser/files/saved")
        .then((value) => {
          if (generation === savedRequest.current) setSaved(Array.isArray(value) ? value : []);
        })
        .catch(() => {});
    };
    refresh();
    window.addEventListener("cage-download-saved", refresh);
    return () => {
      savedRequest.current++;
      window.removeEventListener("cage-download-saved", refresh);
    };
  }, [open]);
  const items = downloads.map((item) => {
    const local = saved.find((entry) => entry.id === item.id);
    return local
      ? {
          ...item,
          ...local,
          localSaved: true,
          state: "saved",
          retryable: false,
          error: "",
        }
      : item;
  });
  // Saved history spans both sources. In the desktop panel, merge local
  // destinations only for downloads known to the desktop broker.
  for (const item of desktop ? [] : saved)
    if (!items.some((entry) => entry.id === item.id))
      items.push({ ...item, localSaved: true, state: "saved" });
  const failed = items.some((item) => item.state === "failed" || item.openError);
  const labels = {
    downloading: "正在下载",
    saving: remote ? "正在保存到云端" : "正在保存到本机",
    saved: remote ? "已保存到云端" : "已保存到本机",
    failed: "保存失败",
    canceled: "下载已取消",
  };
  return (
    <>
      <button
        ref={trigger}
        className={
          menu
            ? "browser-menu-item browser-download-button"
            : desktop ? "browser-download-button" : "icon-button browser-download-button"
        }
        role={menu ? "menuitem" : undefined}
        aria-label={desktop ? "ChatGPT / Codex 下载" : "浏览器下载"}
        aria-haspopup="dialog"
        aria-expanded={open}
        aria-controls={open ? panelId : undefined}
        title={failed ? "有下载需要处理，点击查看" : "下载文件"}
        onClick={() => setOpen((value) => !value)}
      >
        <ArrowDownToLine size={16} />
        {failed && !menu && <span className="browser-download-warning" aria-hidden="true" />}
        {(menu || desktop) && <span>下载</span>}
      </button>
      {open &&
        createPortal(
          <section
            ref={panel}
            id={panelId}
            className="browser-download-panel"
            role="dialog"
            aria-label="下载文件"
            data-browser-dialog
          >
            <header className="browser-download-heading">
              <h2>下载</h2>
              <button
                className="icon-button"
                aria-label="关闭面板"
                title="关闭下载"
                onClick={() => {
                  setOpen(false);
                  (anchorRef?.current || trigger.current)?.focus();
                }}
              >
                <X size={17} />
              </button>
            </header>
            <div className="browser-download-list">
              {!items.length && (
                <div className="browser-download-empty">
                  <ArrowDownToLine size={28} />
                  <strong>暂无下载</strong>
                  <p>下载的文件会显示在这里。</p>
                </div>
              )}
              {items.map((item) => (
                <article key={item.id} className="browser-download-item">
                  <File
                    size={22}
                    className="browser-download-file-icon"
                    aria-hidden="true"
                  />
                  <div className="browser-download-content">
                    <strong title={item.name}>{item.name}</strong>
                    <p className="download-status">
                      <span className="download-state">
                        {item.localSaved
                          ? "已保存到本机"
                          : labels[item.state] || "状态待确认"}
                        {item.state === "downloading" &&
                          item.totalBytes > 0 &&
                          ` · ${Math.min(100, Math.floor((item.receivedBytes / item.totalBytes) * 100))}%`}
                      </span>
                      {item.path && (
                        <span className="download-path" title={item.path}>
                          {remote
                            ? item.localSaved
                              ? "本机："
                              : "云端："
                            : ""}
                          {item.path}
                        </span>
                      )}
                    </p>
                    {item.state === "downloading" && (
                      <progress
                        aria-label={`${item.name} 下载进度`}
                        value={
                          item.totalBytes > 0 ? item.receivedBytes : undefined
                        }
                        max={item.totalBytes > 0 ? item.totalBytes : 1}
                      />
                    )}
                    {item.error && <p role="status">{item.error}</p>}
                    {item.openError && <p role="status">{item.openError}</p>}
                    {(item.state === "saved" || item.retryable) && (
                      <div className="download-actions">
                        {(item.state === "saved" ||
                          item.target !== "desktop") && (
                          <button
                            className="download-text-action"
                            disabled={Boolean(retrying)}
                            onClick={async () => {
                              setRetrying(item.id);
                              try {
                                await saveDownload(item, onStatus);
                              } catch (error) {
                                onStatus(error.message);
                              } finally {
                                setRetrying("");
                              }
                            }}
                          >
                            <Save size={13} />
                            {retrying === item.id ? "正在保存…" : "另存为…"}
                          </button>
                        )}
                        {nativeAvailable() &&
                          item.state === "saved" &&
                          (!remote || item.localSaved) &&
                          [
                            ["open", "打开文件"],
                            ["reveal", "在文件夹中显示"],
                          ].map(([operation, label]) => (
                            <button
                              className={
                                operation === "open"
                                  ? "download-text-action"
                                  : "icon-button download-reveal"
                              }
                              key={operation}
                              aria-label={label}
                              title={label}
                              onClick={async () => {
                                try {
                                  await native("browserDownloadAction", {
                                    operation,
                                    id: item.id,
                                  });
                                } catch (error) {
                                  onStatus(error.message);
                                }
                              }}
                            >
                              {operation === "reveal" ? (
                                <FolderOpen size={16} />
                              ) : (
                                label
                              )}
                            </button>
                          ))}
                        {item.retryable && (
                          <button
                            className="download-text-action"
                            disabled={!ready || Boolean(retrying)}
                            onClick={async () => {
                              setRetrying(item.id);
                              try {
                                await api(
                                  item.target === "desktop"
                                    ? "/input/files/download-retry"
                                    : "/browser/download-retry",
                                  {
                                    id: item.id,
                                    ...(item.target === "desktop"
                                      ? { target: "desktop" }
                                      : {}),
                                  },
                                );
                              } catch (error) {
                                onStatus(error.message);
                              } finally {
                                setRetrying("");
                              }
                            }}
                          >
                            {retrying === item.id ? "正在重试…" : "重试保存"}
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                </article>
              ))}
            </div>
          </section>,
          document.body,
        )}
    </>
  );
}
