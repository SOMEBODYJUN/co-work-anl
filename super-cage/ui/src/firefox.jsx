import React, { useEffect, useRef, useState } from "react";
import { api } from "./api";
import { ExpandSidebar } from "./pane-headers";
import { RemoteView } from "./views";
import "./claude-desktop.css";

export function Firefox({ status, visible, onStatus, onReturn, onExpand, sidebarCollapsed, retryLogin }) {
  const [browser, setBrowser] = useState(null);
  const [error, setError] = useState("");
  const [job, setJob] = useState(null);
  const [reading, setReading] = useState(0);
  const pending = useRef(false);
  const [submitting, setSubmitting] = useState(false);
  const currentJob = status.job;
  const busy = submitting || currentJob?.running || Boolean(job);
  useEffect(() => {
    if (!visible || !status.ready) return;
    const controller = new AbortController();
    const read = async () => {
      try {
        const value = await api("/firefox", undefined, undefined, undefined, { signal: controller.signal });
        if (!controller.signal.aborted) setBrowser(value);
      } catch (failure) {
        if (!controller.signal.aborted) setError(failure.message);
      }
    };
    void read();
    const timer = setInterval(read, 4000);
    return () => { controller.abort(); clearInterval(timer); };
  }, [visible, status.ready, currentJob?.id, currentJob?.running, reading]);

  useEffect(() => {
    if (!job || currentJob?.id === job.previous) return;
    if (currentJob?.id === job.id && currentJob.running) return;
    setJob(null);
    if (currentJob?.id !== job.id || currentJob.canceled) setError("Firefox 操作已中断，请核对状态后重试。");
    else if (currentJob.error) setError(currentJob.error);
    setReading(value => value + 1);
  }, [job, currentJob]);

  const run = async action => {
    if (pending.current || busy) return;
    pending.current = true;
    setSubmitting(true);
    setError("");
    const previous = currentJob?.id;
    try {
      const started = await api(`/firefox/${action}`, {});
      if (!started?.id) throw new Error("未收到 Firefox 操作编号，请重读状态。");
      setJob({ id: started.id, previous });
    } catch (failure) {
      setError(failure.message);
    } finally {
      pending.current = false;
      setSubmitting(false);
    }
  };

  return <section className="claude-desktop-view" aria-label="独立 Firefox">
    <header className="chrome terminal-chrome"><div className="content-heading">
      {sidebarCollapsed && <ExpandSidebar onClick={onExpand} />}
      <strong>独立 Firefox</strong>
      <div className="heading-actions">
        <button onClick={onReturn}>返回 ChatGPT / Codex</button>
        {browser?.running && <button disabled={busy} onClick={() => run("stop")}>关闭 Firefox</button>}
      </div>
    </div></header>
    {retryLogin && <div className="connection-banner" role="status">准备好 Firefox 后，返回 ChatGPT / Codex 重新发起登录。</div>}
    {error && <div className="connection-banner" role="alert">{error}</div>}
    {job && <div className="desktop-progress" role="status">{currentJob?.message || "正在处理 Firefox…"}</div>}
    <div className="desktop-screen">
      {browser?.running && status.ready ? <RemoteView desktop desktopPath="/firefox" standalone visible={visible} onStatus={onStatus} /> :
        <div className="desktop-empty">
          <h2>Firefox ESR</h2>
          <p>使用 Debian 客机内独立保存的浏览器资料，手动浏览网站和完成授权。</p>
          {browser?.failed && <p>Firefox 启动失败。请重试打开。</p>}
          <div className="desktop-actions">
            {browser && <button className="primary" disabled={busy || !status.ready} onClick={() => run(browser.installed ? "start" : "install")}>
              {browser.installed ? "打开 Firefox" : "下载并安装 Firefox"}
            </button>}
            {browser?.installed && <button disabled={busy || !status.ready} onClick={() => run("install")}>检查 Firefox 更新</button>}
            {!browser && <button disabled={!status.ready} onClick={() => { setError(""); setReading(value => value + 1); }}>重新读取状态</button>}
          </div>
        </div>}
    </div>
  </section>;
}
