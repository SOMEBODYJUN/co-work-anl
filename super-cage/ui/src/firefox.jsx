import React, { useEffect, useRef, useState } from "react";
import { ArrowLeft, Clipboard, Globe2 } from "lucide-react";
import { api } from "./api";
import { BrowserDownloads } from "./browser-downloads";
import { DesktopCommands } from "./desktop-workspace";
import { displayKey, displaySessions } from "./remote-session.js";
import { RemoteView } from "./views";
import { useWindowVisibility } from "./window-visibility";
import { matchesPreviousJob } from "./job-previous.mjs";
import "./claude-desktop.css";

export function Firefox({ status, active = true, focused = active, visible, split, commands, remoteRef, onStatus, onReturn, retryLogin, jobs }) {
  const windowVisible = useWindowVisibility();
  const [browser, setBrowser] = useState(() => status.ready &&
    displaySessions.get(displayKey(true, "/firefox"))?.state === "connected" ? { installed: true, running: true } : null);
  const [error, setError] = useState("");
  const [statusError, setStatusError] = useState("");
  const [job, setJob] = useState(null);
  const [reading, setReading] = useState(0);
  const [collecting, setCollecting] = useState(false);
  const picker = useRef(null);
  const collectDownload = async () => {
    if (picker.current || !status.ready || !browser?.running) return;
    const controller = new AbortController();
    picker.current = controller;
    setCollecting(true);
    remoteRef.current?.focus();
    try {
      const result = await api("/firefox/download", {}, undefined, undefined, { signal: controller.signal });
      if (controller.signal.aborted || result.canceled) return;
      if (result.empty) {
        onStatus("Firefox 的 Downloads 目录还没有可取回的文件，请等待下载完成。");
        return;
      }
      if (!result.id || !result.path) throw new Error("未收到本机保存位置，请查看下载记录后重试。");
      window.dispatchEvent(new CustomEvent("cage-download-saved", { detail: result }));
      onStatus(`已取回“${result.name}”，在 Firefox 下载中打开或另存为`);
    } catch (error) {
      if (!controller.signal.aborted) onStatus(error.message);
    } finally {
      picker.current = null;
      setCollecting(false);
    }
  };
  // Switching panes must not abort a file already selected in Firefox.
  useEffect(() => () => picker.current?.abort(), [status.ready, browser?.running]);
  const pending = useRef(false);
  const opened = useRef(false);
  const [submitting, setSubmitting] = useState(false);
  const currentJob = status.job;
  const busy = submitting || currentJob?.running || Boolean(job || jobs?.blocked || status.environment_update_required);
  useEffect(() => {
    if (!status.ready || browser?.running === false) displaySessions.release(displayKey(true, "/firefox"));
  }, [status.ready, browser?.running]);
  useEffect(() => {
    if (!status.ready) {
      opened.current = false;
      setBrowser(null);
      setStatusError("");
      return;
    }
    if (!active) opened.current = false;
    if (!visible || !windowVisible) return;
    const controller = new AbortController();
    let timer;
    const read = async () => {
      try {
        const value = await api("/firefox", undefined, undefined, undefined, { signal: controller.signal });
        if (controller.signal.aborted) return;
        setStatusError("");
        setBrowser(value);
        if (!opened.current && !busy) {
          if (value.installed && !value.running && !value.failed && !value.repair_required && !retryLogin) {
            void run("start");
          } else opened.current = true;
        }
      } catch (failure) {
        if (!controller.signal.aborted) setStatusError(failure.message);
      }
      // A guest read can outlast one interval. A late "stopped" response
      // must never disconnect a newer, running authorization screen.
      if (!controller.signal.aborted) timer = setTimeout(read, 4000);
    };
    void read();
    return () => { controller.abort(); clearTimeout(timer); };
  }, [active, visible, windowVisible, status.ready, currentJob?.id, busy, reading, retryLogin]);

  useEffect(() => {
    if (!job) return;
    const finish = value => {
      if (value?.id === job.id && value.running) return;
      setJob(null);
      jobs?.release();
      if (value?.id !== job.id || value.canceled) setError("Firefox 操作已中断，请核对状态后重试。");
      else if (value.error) setError(value.error);
      else if (job.action === "install") opened.current = false;
      setReading(value => value + 1);
    };
    if (status.vm_running === false) return finish(null);
    if (currentJob?.id === job.id) return finish(currentJob);
    if (matchesPreviousJob(currentJob?.id, job.previous)) return;
    // On a fresh VM the last poll can have no job id. Check the server before
    // giving the other pane permission to submit a new job.
    let live = true;
    void api("/status").then(
      value => { if (live) finish(value?.job); },
      () => { if (live) finish(null); },
    );
    return () => { live = false; };
  }, [job, currentJob, status.vm_running]);

  const run = async action => {
    if (pending.current || busy) return;
    if (jobs && !jobs.claim()) return;
    pending.current = true;
    opened.current = true;
    setSubmitting(true);
    setError("");
    const previous = currentJob?.id;
    try {
      const started = await api(`/firefox/${action}`, {});
      if (!started?.id) throw new Error("未收到 Firefox 操作编号，请重读状态。");
      setJob({ id: started.id, previous, action });
    } catch (failure) {
      jobs?.release();
      setError(failure.message);
    } finally {
      pending.current = false;
      setSubmitting(false);
    }
  };

  const reread = () => {
    setStatusError("");
    setReading(value => value + 1);
  };

  return <section className="claude-desktop-view" aria-label="独立 Firefox">
    {active && <DesktopCommands target={commands} label={split ? "Firefox 更多操作" : undefined} quick={<>
      <BrowserDownloads firefox={{ collect: collectDownload, busy: collecting }}
        ready={Boolean(status.ready && browser?.running)} onStatus={onStatus} />
      {browser?.running && <button aria-label="粘贴文本" title="粘贴文本" disabled={!status.ready}
        onClick={() => remoteRef.current?.paste()}><Clipboard size={16} /></button>}
      {onReturn && <button aria-label="返回登录终端" title="返回登录终端" onClick={onReturn}>
        <ArrowLeft size={16} /><span>返回登录终端</span>
      </button>}
    </>}>
      <button disabled={!status.ready} onClick={reread}>刷新 Firefox 状态</button>
      {browser?.running && <button disabled={busy} onClick={() => run("info")}>浏览器信息</button>}
      {browser?.installed && !browser.running && <button disabled={busy || !status.ready} onClick={() => run("install")}>检查 Firefox 更新</button>}
      {browser?.running && <button disabled={busy} onClick={() => run("stop")}>关闭 Firefox</button>}
    </DesktopCommands>}
    {retryLogin && <div className="connection-banner" role="status">{onReturn
      ? "未能在 Firefox 打开授权页。请确认 Firefox 已安装，再返回登录终端重试。"
      : "登录交接未完成。请确认 Firefox 已打开，再返回 ChatGPT / Codex 重新发起登录。"}</div>}
    {(error || statusError) && <div className="connection-banner" role="alert">{error || statusError}</div>}
    {(submitting || job || currentJob?.running && currentJob?.kind?.startsWith("firefox-")) &&
      <div className="desktop-progress" role="status">{currentJob?.running && currentJob.message || "正在处理 Firefox…"}</div>}
    <div className="desktop-screen">
      {browser?.running && status.ready ? (active && <RemoteView ref={remoteRef} desktop desktopPath="/firefox" standalone visible={visible} focused={focused} keyboard={status.keyboard} onStatus={onStatus} />) :
        status.ready && !browser && !statusError ? <div className="desktop-empty" role="status">正在读取 Firefox 状态…</div> :
        <div className="desktop-empty">
          <Globe2 size={36} aria-hidden="true" />
          <h2>Firefox</h2>
          {browser && !browser.installed && !browser.repair_required && <p>安装后可在此浏览网页和完成登录。</p>}
          {browser?.repair_required ? <p>Firefox 的安装不完整，请先修复。已有的浏览资料会保留。</p> :
            browser?.failed && <p>Firefox 启动失败。请重试打开。</p>}
          <div className="desktop-actions">
            {browser && <button className="primary" disabled={busy || !status.ready} onClick={() => run(browser.installed ? "start" : "install")}>
              {browser.repair_required ? "修复 Firefox" : browser.installed ? "打开 Firefox" : "下载并安装 Firefox"}
            </button>}
            {!browser && <button disabled={!status.ready} onClick={reread}>重新读取状态</button>}
          </div>
        </div>}
    </div>
  </section>;
}
