import React from "react";
import { FileCode2, FolderOpen, Globe2, House, Monitor, TerminalSquare } from "lucide-react";
import { projectName } from "./workspace-state.mjs";
import { ExpandSidebar } from "./pane-headers";
import "./developer-workspace.css";

// This selects Cage's file/terminal context. The official application owns its
// own project chooser; changing this field must never imply an app handoff.
export function DeveloperToolbar({ workspace, projects, groups, disabled, terminalDisabled = disabled, editorAvailable,
  active, appsHidden, terminalOpen, showSidebarButton, onExpand, onProject, onOpenProject, onFiles, onTerminal, onHome, onApp }) {
  const paths = [...new Set([workspace, ...projects].filter(Boolean))];
  return <header className="chrome developer-toolbar" aria-label="项目工作区">
    {showSidebarButton && <ExpandSidebar onClick={onExpand} />}
    <button type="button" className="icon-button" aria-label="返回工作台" title="返回工作台" onClick={onHome}><House size={16} /></button>
    <label className="developer-project">
      <span>Cage 项目</span>
      <select aria-label="当前 Cage 项目" title={workspace || "选择项目文件夹"} value={workspace || ""}
        disabled={disabled} onChange={event => onProject(event.target.value)}>
        {!workspace && <option value="">选择项目文件夹</option>}
        {paths.map(path => <option key={path} value={path}>{projectName(path, groups)} · {path}</option>)}
      </select>
    </label>
    <button type="button" className="icon-button" aria-label="打开项目文件夹" title="打开项目文件夹" disabled={disabled} onClick={onOpenProject}><FolderOpen size={16} /></button>
    <nav aria-label="项目工具">
      <button type="button" disabled={disabled || !editorAvailable} onClick={onFiles} aria-pressed={active === "files"} title="打开当前项目的文件">
        <FileCode2 size={16} /><span>文件</span>
      </button>
      <button type="button" disabled={terminalDisabled} onClick={onTerminal} aria-label="项目终端" aria-pressed={terminalOpen}
        title="打开或收起项目终端；收起后任务继续运行">
        <TerminalSquare size={16} /><span>终端</span>
      </button>
    </nav>
    {!appsHidden && <nav className="developer-apps" aria-label="应用入口">
      <button type="button" aria-label="进入 ChatGPT / Codex" aria-pressed={active === "chatgpt"} disabled={disabled} onClick={() => onApp("chatgpt")}>
        <Monitor size={16} /><span>ChatGPT / Codex</span>
      </button>
      <button type="button" aria-label="进入 Firefox" aria-pressed={active === "firefox"} disabled={disabled} onClick={() => onApp("firefox")}>
        <Globe2 size={16} /><span>Firefox</span>
      </button>
    </nav>}
  </header>;
}
