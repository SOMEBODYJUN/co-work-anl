import React, { useEffect, useRef, useState } from "react";
import { api } from "./api";
import { ExpandSidebar } from "./pane-headers";
import { displayKey, displaySessions } from "./remote-session.js";
import { RemoteView } from "./views";
import { useWindowVisibility } from "./window-visibility";
import "./claude-desktop.css";

export function Firefox({ status, visible, remoteRef, onStatus, onReturn, onChatGPT, onExpand, sidebarCollapsed, retryLogin, returnToLogin }) {
  const windowVisible = useWindowVisibility();
  const [browser, setBrowser] = useState(() => status.ready &&
    displaySessions.get(displayKey(true, "/firefox"))?.state === "connected" ? { installed: true, running: true } : null);
  const [error, setError] = useState("");
  const [statusError, setStatusError] = useState("");
  const [job, setJob] = useState(null);
  const [reading, setReading] = useState(0);
  const pending = useRef(false);
  const [submitting, setSubmitting] = useState(false);
  const currentJob = status.job;
  const busy = submitting || currentJob?.running || Boolean(job);
  useEffect(() => {
    if (!status.ready || browser?.running === false) displaySessions.release(displayKey(true, "/firefox"));
  }, [status.ready, browser?.running]);
  useEffect(() => {
    if (!status.ready) {
      setBrowser(null);
      setStatusError("");
      return;
    }
    if (!visible || !windowVisible) return;
    const controller = new AbortController();
    let timer;
    const read = async () => {
      try {
        const value = await api("/firefox", undefined, undefined, undefined, { signal: controller.signal });
        if (controller.signal.aborted) return;
        setStatusError("");
        setBrowser(value);
      } catch (failure) {
        if (!controller.signal.aborted) setStatusError(failure.message);
      }
      // A guest read can outlast one interval. A late "stopped" response
      // must never disconnect a newer, running authorization screen.
      if (!controller.signal.aborted) timer = setTimeout(read, 4000);
    };
    void read();
    return () => { controller.abort(); clearTimeout(timer); };
  }, [visible, windowVisible, status.ready, currentJob?.id, currentJob?.running, reading]);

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
        {browser?.running && <button disabled={busy} onClick={() => remoteRef.current?.paste()}>粘贴文本</button>}
        {browser?.running && <button disabled={busy} onClick={() => run("info")}>浏览器信息</button>}
        <button onClick={onReturn}>{returnToLogin ? "返回登录终端" : "返回 ChatGPT / Codex"}</button>
        {returnToLogin && <button onClick={onChatGPT}>切到 ChatGPT</button>}
        {browser?.running && <button disabled={busy} onClick={() => run("stop")}>关闭 Firefox</button>}
      </div>
    </div></header>
    {retryLogin && <div className="connection-banner" role="status">{returnToLogin
      ? "未能在 Firefox 打开授权页。请确认 Firefox 已安装，再返回登录终端重试。"
      : "登录交接未完成。请确认 Firefox 已打开，再返回 ChatGPT / Codex 重新发起登录。"}</div>}
    {(error || statusError) && <div className="connection-banner" role="alert">{error || statusError}</div>}
    {job && <div className="desktop-progress" role="status">{currentJob?.message || "正在处理 Firefox…"}</div>}
    <div className="desktop-screen">
      {browser?.running && status.ready ? <RemoteView ref={remoteRef} desktop desktopPath="/firefox" standalone visible={visible} keyboard={status.keyboard} onStatus={onStatus} /> :
        status.ready && !browser && !statusError ? <div className="desktop-empty" role="status">正在连接 Firefox…</div> :
        <div className="desktop-empty">
          <h2>Firefox ESR</h2>
          <p>使用 Debian 客机内独立保存的浏览器资料，手动浏览网站和完成授权。</p>
          {browser?.repair_required ? <p>Firefox 的安装不完整，请先修复。已有的浏览资料会保留。</p> :
            browser?.failed && <p>Firefox 启动失败。请重试打开。</p>}
          <div className="desktop-actions">
            {browser && <button className="primary" disabled={busy || !status.ready} onClick={() => run(browser.installed ? "start" : "install")}>
              {browser.repair_required ? "修复 Firefox" : browser.installed ? "打开 Firefox" : "下载并安装 Firefox"}
            </button>}
            {browser?.installed && <button disabled={busy || !status.ready} onClick={() => run("install")}>检查 Firefox 更新</button>}
            {!browser && <button disabled={!status.ready} onClick={() => { setStatusError(""); setReading(value => value + 1); }}>重新读取状态</button>}
          </div>
        </div>}
    </div>
  </section>;
}
