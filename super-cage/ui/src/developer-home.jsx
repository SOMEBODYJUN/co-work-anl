import React, { useMemo } from "react";
import { ArrowRight, Columns2, FileCode2, FolderOpen, Globe2, LoaderCircle, Monitor, Plus, Settings2, TerminalSquare } from "lucide-react";
import { developerProjectWork } from "./developer-home-state.mjs";
import { isCodexSession, isCodexTab, ownerState } from "./session-provider.mjs";
import { projectName } from "./workspace-state.mjs";
import { ProviderMark } from "./provider-mark";
import { ExpandSidebar } from "./pane-headers";
import "./developer-home.css";

export function DeveloperHome({
  workspace, groups, projects, tabs, sessions, ready, running, canOpenDesktop, busy, canContinue,
  openingWork, resumeLabel, onContinueWork, onProjectSelect, onTerminalOpen,
  onDesktopEntry, showDesktopAlternatives, onCodexHome, onEditor, editorAvailable, onNewTerminal,
  onNewTerminalHere, homeTerminalTrigger, onOpenProject, projectsAvailable, terminalMenuAt,
  onSessionOpen, openingSession, sessionOpenError, sessionLoaded, sessionLoading,
  sessionError, onSessionRefresh, formatTime, statusLabel, networkMode, runtimeLabel,
  showMaintenance, environment, networkNotice, notices, onSettings, onDetails, hasDetails,
  showSidebarButton, onExpand,
}) {
  const name = workspace ? projectName(workspace, groups) : "打开项目文件夹";
  const { terminals, recent } = useMemo(() => developerProjectWork(workspace, groups, tabs, sessions), [workspace, groups, tabs, sessions]);
  const toolsDisabled = !ready || busy;
  const opening = Boolean(openingWork);
  return (
    <div className="developer-home">
      <div className="developer-home-content">
        <header className="developer-home-heading">
          <div className="developer-home-project">
            <div className="developer-home-titlebar">
              {showSidebarButton && <ExpandSidebar onClick={onExpand} />}
              <p className="developer-home-kicker">工作台 <span>/ 当前项目</span></p>
            </div>
            <h1><FolderOpen size={23} aria-hidden="true" />{name}</h1>
            <p className="developer-home-path" title={workspace || undefined}>{workspace || "选择你的代码或数据文件夹"}</p>
          </div>
          {workspace ? (
            <div className="developer-home-entry">
              <button type="button" className="primary developer-home-continue" disabled={!canContinue || opening}
                onClick={() => onContinueWork?.(workspace)}>
                {opening ? <LoaderCircle size={16} className="spin" /> : <ArrowRight size={16} />}
                {opening ? "正在打开工作区…" : resumeLabel || "继续工作"}
              </button>
              <span>ChatGPT / Codex 与项目终端</span>
            </div>
          ) : ready && projectsAvailable && (
            <button type="button" className="primary developer-home-continue" disabled={busy} onClick={() => onOpenProject("")}>
              <FolderOpen size={16} />打开项目
            </button>
          )}
        </header>

        <section className="developer-home-tools" aria-label="工作区工具">
          <div className="developer-home-project-tools">
            <button type="button" disabled={toolsDisabled || !editorAvailable || !workspace} onClick={() => onEditor(workspace)}>
              <FileCode2 size={16} />文件
            </button>
            <button type="button" disabled={!running || busy} aria-haspopup="menu" data-terminal-location="developer-home"
              ref={homeTerminalTrigger} onClick={event => workspace ? onNewTerminal(workspace, event.currentTarget) : onNewTerminalHere(event)}>
              <TerminalSquare size={16} />新建终端
            </button>
            {terminalMenuAt("developer-home")}
          </div>
          <div className="developer-home-layout-tools">
            <button type="button" disabled={!canOpenDesktop} onClick={() => onDesktopEntry("chatgpt")}>
              <Monitor size={16} />ChatGPT / Codex
            </button>
            <button type="button" disabled={!canOpenDesktop} aria-label="并排显示 ChatGPT / Codex 和 Firefox" onClick={() => onDesktopEntry("split")}>
              <Columns2 size={16} />并排查资料
            </button>
            <button type="button" disabled={!canOpenDesktop} onClick={() => onDesktopEntry("firefox")}>
              <Globe2 size={16} />Firefox
            </button>
            {showDesktopAlternatives && <button type="button" disabled={!canOpenDesktop} onClick={() => onDesktopEntry("browser")}>内置浏览器</button>}
            {onCodexHome && <button type="button" onClick={onCodexHome}>原版 Codex</button>}
          </div>
        </section>

        <section className={"developer-home-environment" + (showMaintenance ? " needs-attention" : "")} aria-label="环境状态">
          {showMaintenance ? environment : <div className="developer-home-environment-line">
            <span className="developer-home-environment-state"><i className={`status-dot ${networkMode}`} />{statusLabel}</span>
            <span className="developer-home-runtime">{runtimeLabel}</span>
            <button type="button" className="text-button" onClick={() => onSettings("project")}><Settings2 size={14} />环境设置</button>
            {hasDetails && <button type="button" className="text-button" onClick={onDetails}>操作详情</button>}
          </div>}
          {networkNotice}
        </section>
        {notices}

        <div className="developer-home-columns">
          <section className="developer-home-work" aria-labelledby="developer-current-work">
            <div className="developer-home-section-heading">
              <h2 id="developer-current-work">当前工作</h2>
              {terminals.length > 0 && <span>{terminals.length} 个终端已打开</span>}
            </div>
            {terminals.length > 0 && <ul className="developer-home-work-list">
              {terminals.map(tab => <li key={tab.id}>
                <button type="button" className="developer-home-work-row" disabled={tab.pending || !onTerminalOpen || (busy && tab.herdr_detached)}
                  onClick={() => onTerminalOpen?.(tab)} aria-label={`返回终端「${tab.custom_title || tab.title || "终端"}」`}>
                  {isCodexTab(tab) || tab.terminalKind === "codex"
                    ? <ProviderMark provider="codex" className="developer-home-work-icon" />
                    : <TerminalSquare size={17} className="developer-home-work-icon" />}
                  <span className="developer-home-work-text"><strong>{tab.custom_title || tab.title || "终端"}</strong><small>{tab.workspace}</small></span>
                  {tab.pending ? <LoaderCircle size={14} className="spin" /> : <span className="developer-home-work-state"><i className="live-dot" />已打开</span>}
                  <ArrowRight size={14} className="developer-home-row-arrow" />
                </button>
              </li>)}
            </ul>}
            {recent.length > 0 && <>
              <h3 className="developer-home-subheading">最近终端会话</h3>
              <ul className="developer-home-work-list">
                {recent.map(session => {
                  const codex = isCodexSession(session);
                  const owner = codex ? ownerState(session) : null;
                  const elsewhere = !codex && session.running && !session.active;
                  const openingSessionHere = openingSession === session.id;
                  const error = sessionOpenError?.id === session.id ? sessionOpenError.message : "";
                  return <li key={session.id}>
                    <button type="button" className="developer-home-work-row" aria-label={`继续会话「${session.title}」`}
                      disabled={toolsDisabled || openingSessionHere || elsewhere}
                      title={elsewhere ? "其他窗口占用中，退出原会话后可接续" : owner?.muted ? owner.tooltip : session.title}
                      aria-describedby={error ? "home-open-error-" + session.id : undefined} onClick={() => onSessionOpen(session)}>
                      <ProviderMark provider={codex ? "codex" : "claude"} accountNumber={session.claudeAccountNumber} className="developer-home-work-icon" />
                      <span className="developer-home-work-text"><strong>{session.title}</strong><small>{[session.codexAccountLabel, formatTime(session.updated_at)].filter(Boolean).join(" · ")}</small></span>
                      {openingSessionHere ? <LoaderCircle size={14} className="spin" /> : owner?.muted ? <span className="chip">{owner.label}</span>
                        : session.active ? <span className="developer-home-work-state"><i className="live-dot" />正在工作</span>
                        : elsewhere ? <span className="chip">其他窗口</span> : null}
                      <ArrowRight size={14} className="developer-home-row-arrow" />
                    </button>
                    {error && <p id={"home-open-error-" + session.id} className="home-row-error" role="alert">{error}</p>}
                  </li>;
                })}
              </ul>
            </>}
            {!terminals.length && !recent.length && <div className="developer-home-empty">
              <TerminalSquare size={20} aria-hidden="true" />
              <div><strong>{!ready ? "工作会在这里接上" : !sessionLoaded || sessionLoading ? "正在读取终端会话…" : "从这个项目开始"}</strong>
                <p>{!ready ? "启动环境后，可返回项目终端和最近的命令行会话。" : "继续工作会打开 ChatGPT / Codex 和项目终端。"}</p></div>
            </div>}
            {sessionError && <p className="developer-home-session-error" role="status">会话列表暂未更新。<button type="button" className="text-button" disabled={sessionLoading || !ready} onClick={onSessionRefresh}>重新读取</button></p>}
            <p className="developer-home-work-note">这里列出项目终端；应用内的项目和对话在 ChatGPT / Codex 中继续。</p>
          </section>

          <section className="developer-home-projects" aria-labelledby="developer-project-list">
            <div className="developer-home-section-heading"><h2 id="developer-project-list">项目文件夹</h2>
              {projectsAvailable && projects.length > 0 && <button type="button" className="icon-button" aria-label="打开其他项目文件夹" disabled={busy} onClick={() => onOpenProject("")}><Plus size={16} /></button>}
            </div>
            {projects.length ? <ul className="developer-home-project-list">{projects.map(project => <li key={project.path}>
              <button type="button" className="developer-home-project-row" aria-current={project.path === workspace ? "true" : undefined}
                disabled={!onProjectSelect && (busy || !onContinueWork)} title={project.folders.join("\n")}
                onClick={() => onProjectSelect ? onProjectSelect(project.path) : onContinueWork?.(project.path)}>
                <FolderOpen size={16} /><span><strong>{project.name}</strong><small>{project.path}</small></span>
                {project.path === workspace && <span className="developer-home-selected">当前</span>}
              </button>
            </li>)}</ul> : <p className="developer-home-project-empty">打开本机文件夹，代码和数据会保留在原位置。</p>}
            {projectsAvailable && projects.length > 0 && <button type="button" className="text-button developer-home-add-project" disabled={busy} onClick={() => onOpenProject("")}><FolderOpen size={14} />打开其他文件夹…</button>}
          </section>
        </div>
        <p className="developer-home-file-note">项目与本机文件夹共享，编辑和删除会同步。</p>
      </div>
    </div>
  );
}
