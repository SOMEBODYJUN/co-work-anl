import React, { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { AlertCircle, Download, Globe2, Monitor, RefreshCw } from "lucide-react";
import { BrowserUploads } from "./browser-uploads";
import { BrowserDownloads } from "./browser-downloads";
import { ProjectDialog } from "./project-dialog";
import { api, nativeAvailable } from "./api";
import { SafetyMessage } from "./safety-message";
import { RemoteView } from "./views";
import { useWindowVisibility } from "./window-visibility";
import { getClientContext, isCloudWorkbench } from "./client-context.mjs";
import { DesktopToolbar, desktopZooms, useDesktopZoom } from "./claude-desktop";
import { DesktopCommands } from "./desktop-workspace";
import { displayKey, displaySessions } from "./remote-session.js";
import { matchesPreviousJob } from "./job-previous.mjs";
import "./claude-desktop.css";

// Keep the last status for this workbench connection so a return to the pane
// can reuse the existing display stream while the next status read completes.
const CHATGPT_STATUS_LIMIT = 8;
const chatgptStatus = new Map();
const statusKey = () => getClientContext().connection_id || "";
const cacheChatGPTStatus = (key, value) => {
  chatgptStatus.delete(key);
  chatgptStatus.set(key, value);
  while (chatgptStatus.size > CHATGPT_STATUS_LIMIT) chatgptStatus.delete(chatgptStatus.keys().next().value);
};

function desktopFailure(desktop) {
  if (!desktop?.failed || desktop.running) return "";
  switch (desktop.failure_reason) {
    case "oom-kill": return "环境内存不足，ChatGPT 已被系统关闭。请在设置中检查计算资源后重新打开。";
    case "resources": return "客机无法分配启动资源。请先关闭不用的应用，再打开 ChatGPT。";
    case "timeout": return "等待 ChatGPT 窗口超时。请重试打开，仍超时可查看操作详情。";
    case "start-limit-hit": return "ChatGPT 连续启动失败。请稍后重试，仍失败可修复安装。";
    case "signal":
    case "core-dump": return "ChatGPT 意外退出。请重新打开应用，若再次退出可查看操作详情。";
    default: return "ChatGPT 未能启动，可重试打开或修复安装。";
  }
}

export function ChatGPTDesktop({
  uploads = [],
  downloads = [],
  status,
  workspace = "",
  onProjectOpened,
  visible,
  remoteRef,
  onStatus,
  onFallback,
  onConfirm,
  onDetails,
  onUseFirefox,
  onExpand,
  sidebarCollapsed,
  unifiedToolbar = false,
  active = true,
  focused = active,
  split = false,
  jobs,
  commands,
}) {
  const [closedChooser, setClosedChooser] = useState("");
  const directoryRequest = uploads.find((item) => item.directory && item.id !== closedChooser);
  const available = !status.guest_system_error && (status.guest_system || "debian-13") === "debian-13";
  const [zoom, setZoom] = useDesktopZoom(false);
  const windowVisible = useWindowVisibility();
  const screenVisible = visible && windowVisible;
  const connection = statusKey();
  const [desktop, setDesktopState] = useState(() => status.vm_running ? chatgptStatus.get(connection) ?? null : null);
  const [error, setError] = useState(null);
  const [statusError, setStatusError] = useState("");
  const [firefox, setFirefox] = useState(null);
  const [firefoxRead, setFirefoxRead] = useState(0);
  const [pendingJob, setPendingJob] = useState(null);
  const opened = useRef(false);
  const jobRef = useRef(null);
  const workbenchJobID = useRef("");
  const statusRequest = useRef(null);
  const statusRevision = useRef(0);
  workbenchJobID.current = status.job?.id;

  const setPending = (job) => {
    jobRef.current = job;
    setPendingJob(job);
    if (!job) jobs?.release();
  };

  const setDesktop = (value) => {
    cacheChatGPTStatus(connection, value);
    // SSH can time out after the original session has already unlocked.
    // A fresh running snapshot supersedes only the failed launch request.
    if (value?.running && value.managed !== false)
      setError(previous => previous?.action === "start" ? null : previous);
    if (!value?.running) displaySessions.release(displayKey(true, "/chatgpt-desktop"));
    setDesktopState(value);
  };

  const ownJob = status.job?.kind?.startsWith("chatgpt-desktop-") || !split && status.job?.kind === "firefox-install";
  const transitioning = desktop?.transition === "activating" || desktop?.transition === "deactivating";
  const busy = !status.vm_running || Boolean(transitioning || pendingJob || status.job?.running || jobs?.blocked);
  const opening = pendingJob?.action === "start" || status.job?.running && status.job.kind === "chatgpt-desktop-start";
  const reason = opening || transitioning ? "" : desktopFailure(desktop);
  const failure = (error?.action === "start" && desktop?.failure_reason && reason) || error?.message || statusError || reason;
  const needsComponents = Boolean(status.environment_update_required);
  const actionsReady = status.ready && !needsComponents;
  const canStart = desktop?.installed && !desktop.repair_required;
  const canPrepareFirefox = !split && available && actionsReady && desktop?.running && nativeAvailable() && !isCloudWorkbench();

  useEffect(() => { if (!active) opened.current = false; }, [active]);
  useEffect(() => {
    if (!status.vm_running) {
      opened.current = false;
      setDesktop(null);
      setError(null);
      setStatusError("");
      setFirefox(null);
    }
    return () => {
      statusRevision.current++;
      statusRequest.current = null;
    };
  }, [status.vm_running, connection]);

  // Check before the first login so the browser can be installed without
  // holding an authorization URL or interrupting the running desktop app.
  useEffect(() => {
    if (!canPrepareFirefox || !screenVisible || busy) return;
    const controller = new AbortController();
    const { signal } = controller;
    api("/firefox", undefined, undefined, undefined, { signal }).then(
      value => { if (!signal.aborted) setFirefox(value); },
      failure => { if (!signal.aborted) setFirefox({ error: failure.message }); },
    );
    return () => controller.abort();
  }, [canPrepareFirefox, screenVisible, busy, firefoxRead]);

  const refresh = async (valid = () => true) => {
    if (!available) return null;
    const revision = statusRevision.current;
    const request = statusRequest.current ??= api("/chatgpt-desktop");
    try {
      const value = await request;
      if (!valid() || revision !== statusRevision.current || statusKey() !== connection) return null;
      setDesktop(value);
      setStatusError("");
      return value;
    } catch (failure) {
      if (valid() && revision === statusRevision.current && statusKey() === connection) setStatusError(failure.message);
      return null;
    } finally {
      if (statusRequest.current === request) statusRequest.current = null;
    }
  };

  const run = async (action) => {
    if (!available || !status.vm_running || jobRef.current) return;
    if (!actionsReady && action !== "stop" && action !== "remove") return;
    if (jobs && !jobs.claim()) return;
    const submitting = { previousID: workbenchJobID.current, action };
    opened.current = true;
    statusRevision.current++;
    statusRequest.current = null;
    setPending(submitting);
    setError(null);
    try {
      const job = await api(action === "firefox-install" ? "/firefox/install" : `/chatgpt-desktop/${action}`, {});
      if (jobRef.current !== submitting) return;
      if (!job?.id) throw new Error("操作未返回任务编号，请核对状态后重试。");
      setPending({ ...submitting, id: job.id });
    } catch (failure) {
      if (jobRef.current !== submitting) return;
      setPending(null);
      setError({ action, message: failure.message });
    }
  };

  useEffect(() => {
    if (!available || !screenVisible || !status.vm_running || status.job?.running) return;
    let disposed = false;
    let timer;
    const poll = async () => {
      const value = await refresh(() => !disposed);
      if (disposed) return;
      // A reconnect can catch a close initiated by another view. Let that
      // close finish without starting a replacement in the same pane.
      if (value?.transition === "deactivating") opened.current = true;
      if (value && !value.transition && !opened.current && actionsReady && !jobs?.blocked) {
        if (value.installed && !value.repair_required && !value.running && !value.failed && !jobRef.current) await run("start");
        else opened.current = true;
      }
      if (!disposed) timer = setTimeout(poll, value?.transition ? 2100 : 5000);
    };
    poll();
    return () => {
      disposed = true;
      clearTimeout(timer);
    };
  }, [available, screenVisible, status.vm_running, status.job?.running, actionsReady, jobs?.blocked]);

  useEffect(() => {
    if (!pendingJob) return;
    if (!status.vm_running) {
      setPending(null);
      return;
    }
    if (!pendingJob.id) return;

    const finish = (job) => {
      if (jobRef.current !== pendingJob) return;
      const matching = job?.id === pendingJob.id;
      if (matching && job.running) return;
      statusRevision.current++;
      statusRequest.current = null;
      setPending(null);
      const action = pendingJob.action;
      if (!matching || job.canceled) {
        setError({ action, message: action === "firefox-install" ? "安装已中断，请核对 Firefox 状态后重试。" : "操作已中断，请核对 ChatGPT 状态后重试。" });
      } else if (job.error) {
        setError({ action, message: job.error });
      } else if (job.kind === "firefox-install") {
        setFirefox(null);
      } else if (["chatgpt-desktop-install", "chatgpt-desktop-update"].includes(job.kind)) {
        if (actionsReady) {
          void run("start");
          return;
        }
        // Resume the automatic start when the workbench reconnects.
        opened.current = false;
      }
      void refresh();
    };

    if (status.job?.id === pendingJob.id) {
      finish(status.job);
      return;
    }
    if (matchesPreviousJob(status.job?.id, pendingJob.previousID)) return;

    // The workbench only exposes the most recent job. Verify a replacement
    // with a fresh read because a status poll may have started before submit.
    let active = true;
    void api("/status").then(
      (current) => { if (active) finish(current?.job); },
      () => { if (active) finish(null); },
    );
    return () => { active = false; };
  }, [pendingJob, status.job, status.vm_running, actionsReady]);

  const update = async () => {
    if (!desktop.running || await onConfirm({
      title: "更新 ChatGPT？",
      body: "请先保存应用内的工作。更新会关闭 ChatGPT，从 OpenAI 官方软件源安装可用版本，再重新打开。登录资料继续保留。",
      confirm: "更新应用",
    })) run("update");
  };
  const remove = async () => {
    if (await onConfirm({
      title: "卸载 ChatGPT？",
      body: "卸载会关闭应用并移除应用包。客机里的项目和应用数据将保留。",
      confirm: "卸载应用",
    })) run("remove");
  };
  const maintenance = <>
    {canStart && <button className="quiet-button" disabled={busy || !actionsReady} onClick={update}>更新应用</button>}
    {desktop?.installed && <button className="quiet-button" disabled={busy} onClick={remove}>卸载应用</button>}
  </>;
  const live = desktop?.running && status.vm_running && !transitioning;
  const preparing = Boolean(pendingJob || status.job?.running && ownJob);
  const recoveryFailure = preparing ? "" : failure;
  const checking = !desktop && !recoveryFailure && status.vm_running;
  const failedStart = Boolean(desktop?.failed || error?.action === "start");
  const preparationTitle = {
    install: "正在安装 ChatGPT…", update: "正在更新 ChatGPT…", remove: "正在卸载 ChatGPT…",
    stop: "正在关闭 ChatGPT…", "firefox-install": "正在安装 Firefox…",
  }[pendingJob?.action || status.job?.kind?.replace("chatgpt-desktop-", "")] || "正在处理应用…";
  const recoveryTitle = !status.vm_running ? "工作环境已停止"
    : needsComponents ? "先更新环境组件"
    : opening ? "正在打开 ChatGPT…"
    : preparing ? preparationTitle
    : checking ? "正在读取 ChatGPT 状态…"
    : recoveryFailure ? failedStart ? "ChatGPT 启动失败" : "ChatGPT 操作未完成"
    : desktop?.repair_required ? "ChatGPT 需要修复"
    : desktop?.installed ? "ChatGPT 已关闭" : "安装 ChatGPT / Codex";
  const recoveryHelp = !status.vm_running ? "启动工作环境后，即可继续使用应用。"
    : needsComponents ? "请先完成工作台提示的环境组件更新。"
    : opening ? status.job?.running && ownJob ? status.job.message : "正在等待应用窗口。"
    : preparing ? status.job?.running && ownJob ? status.job.message : "正在提交操作…"
    : checking ? "正在连接客机内的应用。"
    : desktop?.repair_required ? "ChatGPT 的启动文件缺失或无法执行，请先修复安装。"
    : desktop?.installed ? "重新打开应用，继续上次的工作。"
    : "从 OpenAI 官方软件源下载安装，使用官方应用中的 Codex。";

  return (
    <section className="claude-desktop-view" aria-label="ChatGPT / Codex">
      {!nativeAvailable() && <BrowserUploads requests={uploads} onStatus={onStatus} />}
      {focused && directoryRequest && createPortal(<ProjectDialog
        key={directoryRequest.id}
        formId={`chatgpt-open-project-${directoryRequest.id}`}
        status={status}
        initialPath={workspace}
        activate={false}
        onClose={() => {
          setClosedChooser(directoryRequest.id);
          void api("/input/files/cancel", { target: "desktop", id: directoryRequest.id }).catch((failure) => onStatus(failure.message));
        }}
        onOpened={async (workspace) => {
          await api("/input/files/directory", { target: "desktop", id: directoryRequest.id, workspace });
          setClosedChooser(directoryRequest.id);
          await onProjectOpened(workspace);
        }}
      />, document.body)}
      {unifiedToolbar ? active && <DesktopCommands target={commands} label={split ? "ChatGPT / Codex 更多操作" : undefined}
        quick={<BrowserDownloads desktop downloads={downloads} ready={status.ready} onStatus={onStatus} />}>
        <button disabled={busy || !available} onClick={() => refresh()}>刷新 ChatGPT 状态</button>
        {desktop?.running && <label className="desktop-workspace-zoom">
          显示大小
          <select value={zoom} onChange={event => setZoom(Number(event.target.value))}>
            {desktopZooms.map(value => <option key={value} value={value}>{Math.round(value * 100)}%</option>)}
          </select>
        </label>}
        {desktop?.running && <button disabled={busy} onClick={async () => {
          if (await onConfirm({
            title: "关闭 ChatGPT？",
            body: "请先保存应用内的工作。Firefox 和终端会继续运行。",
            confirm: "关闭应用",
          })) run("stop");
        }}>关闭应用</button>}
        {maintenance}
      </DesktopCommands> : <DesktopToolbar
        title="ChatGPT / Codex"
        desktop={desktop}
        platform="Linux"
        zoom={zoom}
        setZoom={setZoom}
        onConfirm={onConfirm}
        onStop={() => run("stop")}
        busy={busy || !available}
        refresh={() => refresh()}
        sidebarCollapsed={sidebarCollapsed}
        onExpand={onExpand}
        showDeviceCheck={false}
      >
        {maintenance}
      </DesktopToolbar>}
      {failure && live && <div className="connection-banner" role="alert">
        <SafetyMessage message={failure} />
        <button onClick={onDetails}>操作详情</button>
      </div>}
      {desktop?.running && desktop.managed === false && !desktop.native_user_session && <div className="connection-banner" role="status">
        当前应用尚未接入 Codex Cage 账户解锁。请先保存并关闭应用，再重新打开。
      </div>}
      {canPrepareFirefox && firefox?.error && !busy && <div className="connection-banner" role="alert">
        {firefox.error}
        <button onClick={() => { setFirefox(null); setFirefoxRead(value => value + 1); }}>重新检查 Firefox</button>
      </div>}
      {canPrepareFirefox && firefox?.installed === false && !firefox.running && !busy && <div className="connection-banner" role="status">
        {firefox.repair_required ? "独立 Firefox 的安装不完整，请修复后再发起登录。" : "首次登录前，请安装客机内的独立 Firefox。安装后即可在 ChatGPT 中发起登录。"}
        <button onClick={() => run("firefox-install")}>{firefox.repair_required ? "修复 Firefox" : "下载并安装 Firefox"}</button>
      </div>}
      {status.job?.running && ownJob && live && <div className="desktop-progress" role="status">
        <RefreshCw size={16} className="spin" />
        {status.job.message}
        <button className="text-button" onClick={onDetails}>查看进度</button>
      </div>}
      <div className="desktop-screen">
        {!available ? (
          <div className="desktop-empty chatgpt-recovery">
            <Monitor size={22} />
            <h2>当前环境无法打开 ChatGPT</h2>
            <p>当前版本的 Codex Cage 桌面集成需要 Debian 13 客机。</p>
          </div>
        ) : transitioning && status.vm_running ? (
          <div className="desktop-empty chatgpt-recovery" role="status">
            <RefreshCw size={20} className="spin" />
            <h2>{desktop.transition === "activating" ? "正在等待 ChatGPT 窗口…" : "正在关闭 ChatGPT…"}</h2>
            {onDetails && <button className="quiet-button" onClick={onDetails}>查看进度</button>}
          </div>
        ) : desktop?.running && status.vm_running ? (
          active && <RemoteView
            ref={remoteRef}
            desktop
            desktopPath="/chatgpt-desktop"
            zoom={zoom}
            visible={visible}
            focused={focused}
            keyboard={status.keyboard}
            guestPlatform={status.guest_system}
            onStatus={onStatus}
            onFallback={onFallback}
          />
        ) : (
          <div className="desktop-empty chatgpt-recovery" data-failed={Boolean(recoveryFailure)}>
            {preparing || checking ? <RefreshCw size={20} className="spin" />
              : recoveryFailure ? <AlertCircle size={22} /> : <Monitor size={22} />}
            <h2>{recoveryTitle}</h2>
            {recoveryFailure ? <p className="chatgpt-recovery-error" role="alert"><SafetyMessage message={recoveryFailure} /></p>
              : <p role={preparing || checking ? "status" : undefined}>{recoveryHelp}</p>}
            {status.vm_running && !status.ready && !needsComponents && <p role="status">等待客机连接就绪。</p>}
            <div className="desktop-actions">
              {desktop && <button className="primary" disabled={busy || !actionsReady} onClick={() => run(canStart ? "start" : "install")}>
                {canStart ? <Monitor size={16} /> : <Download size={16} />}
                {canStart ? failedStart ? "重试打开" : "打开 ChatGPT / Codex" : desktop.repair_required ? "修复安装" : "下载并安装"}
              </button>}
              {recoveryFailure && onDetails && <button className="quiet-button" onClick={onDetails}>操作详情</button>}
              {preparing && onDetails && <button className="quiet-button" onClick={onDetails}>查看进度</button>}
              {!desktop && <button className="quiet-button" disabled={busy} onClick={() => refresh()}>重新读取状态</button>}
            </div>
            {recoveryFailure && onUseFirefox && <button className="chatgpt-recovery-continue quiet-button" onClick={onUseFirefox}>
              <Globe2 size={15} />继续使用 Firefox
            </button>}
            {canStart && <details className="chatgpt-recovery-maintenance">
              <summary>安装与修复</summary>
              <button className="quiet-button" disabled={busy || !actionsReady} onClick={() => run("install")}>修复安装</button>
              <p>重新安装应用，保留客机中的登录资料和项目文件。</p>
            </details>}
          </div>
        )}
      </div>
    </section>
  );
}
