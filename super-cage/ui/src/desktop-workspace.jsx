import React, { Suspense, useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Ellipsis, Globe2, Monitor, PanelTop } from "lucide-react";
import { ExpandSidebar } from "./pane-headers";
import "./claude-desktop.css";

const apps = [
  { id: "chatgpt", name: "ChatGPT / Codex", Icon: Monitor },
  { id: "firefox", name: "Firefox", Icon: Globe2 },
];

export function DesktopWorkspace({ active, visible = true, onSelect, onBrowser, onFocusActive, onReleaseKeys, sidebarCollapsed, onExpand, fallback, children }) {
  const [visited, setVisited] = useState(() => new Set([active]));
  const [commands, setCommands] = useState(null);
  const tablist = useRef(null);
  useEffect(() => {
    if (!visited.has(active)) setVisited(new Set([...visited, active]));
  }, [active, visited]);

  const switchWithKeyboard = (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
    event.preventDefault();
    const first = event.key === "Home" || (event.key !== "End" && active === "firefox");
    const next = apps[first ? 0 : 1].id;
    event.currentTarget.querySelector(`#desktop-tab-${next}`)?.focus();
    if (next !== active) onSelect(next);
  };

  const focusTabs = (event) => {
    if (event.code !== "F6" || !event.ctrlKey || !event.shiftKey || event.altKey || event.metaKey ||
      event.nativeEvent.isComposing || !event.target.closest(".remote-view")) return;
    event.preventDefault();
    event.stopPropagation();
    onReleaseKeys();
    tablist.current?.querySelector('[aria-selected="true"]')?.focus();
  };

  return <div className="desktop-workspace" hidden={!visible} onKeyDownCapture={focusTabs}>
    <header className="chrome desktop-workspace-bar">
      {sidebarCollapsed && <ExpandSidebar onClick={onExpand} />}
      <div className="desktop-workspace-tabs" ref={tablist} role="tablist" aria-label="桌面应用" onKeyDown={switchWithKeyboard}>
        {apps.map(({ id, name, Icon }) => <button key={id} id={`desktop-tab-${id}`} type="button" role="tab"
          aria-selected={id === active} aria-controls={`desktop-panel-${id}`} tabIndex={id === active ? 0 : -1}
          aria-keyshortcuts="Control+Shift+F6" title={`${name}（Ctrl+Shift+F6 返回切换栏）`} onClick={event => {
            if (id === active) { onFocusActive(); return; }
            // A pointer switch returns input to the guest as soon as it paints.
            // Keyboard activation keeps focus on the tab for continued navigation.
            if (event.detail > 0) event.currentTarget.blur();
            onSelect(id);
          }}>
          <Icon size={15} aria-hidden="true" /><span>{name}</span>
        </button>)}
      </div>
      <div className="desktop-workspace-commands" ref={setCommands}>
        {onBrowser && <button type="button" className="desktop-workspace-browser-link" onClick={onBrowser}
          aria-label="返回浏览器" title="返回浏览器"><PanelTop size={15} aria-hidden="true" /><span>浏览器</span></button>}
      </div>
    </header>
    {apps.map(({ id }) => <div key={id} id={`desktop-panel-${id}`} className="desktop-app-panel" role="tabpanel"
      aria-labelledby={`desktop-tab-${id}`} hidden={id !== active}>
      {(id === active || visited.has(id)) && <Suspense fallback={fallback}>
        {children(id, visible && id === active, commands)}
      </Suspense>}
    </div>)}
  </div>;
}

export function DesktopSurfaceSwitcher({ active = "", disabled = false, browserAvailable = true, onSelect }) {
  const surfaces = [
    { id: "chatgpt", label: "ChatGPT / Codex", Icon: Monitor },
    { id: "firefox", label: "Firefox", Icon: Globe2 },
    { id: "browser", label: "浏览器", Icon: PanelTop },
  ];
  return <nav className="desktop-surface-switcher" aria-label="工作区切换">
    <span className="desktop-surface-switcher-label">快速切换</span>
    <div className="desktop-surface-switcher-buttons" role="tablist" aria-label="工作区应用">
      {surfaces.map(({ id, label, Icon }) => <button key={id} type="button" role="tab"
        aria-selected={id === active} aria-label={`打开${label}`} title={`打开${label}`}
        disabled={disabled || (id === "browser" && !browserAvailable)} onClick={() => onSelect(id)}>
        <Icon size={15} aria-hidden="true" /><span>{label}</span>
      </button>)}
    </div>
  </nav>;
}

export function DesktopCommands({ target, quick, children }) {
  const details = useRef(null);
  const trigger = useRef(null);
  useEffect(() => {
    const clickOutside = event => {
      if (details.current?.open && !details.current.contains(event.target)) details.current.open = false;
    };
    document.addEventListener("pointerdown", clickOutside);
    return () => document.removeEventListener("pointerdown", clickOutside);
  }, []);

  const close = () => {
    details.current.open = false;
    trigger.current.focus();
  };
  if (!target) return null;

  return createPortal(<>
    {quick}
    <details ref={details} className="desktop-workspace-more" onBlur={event => {
      if (!event.currentTarget.contains(event.relatedTarget)) event.currentTarget.open = false;
    }} onKeyDown={event => {
      if (event.key !== "Escape" || !details.current.open) return;
      event.stopPropagation();
      close();
    }}>
      <summary ref={trigger} aria-label="更多操作" title="更多操作"><Ellipsis size={18} aria-hidden="true" /></summary>
      <div className="desktop-workspace-more-items" onClick={event => {
        if (event.target.closest("button")) close();
      }}>{children}</div>
    </details>
  </>, target);
}
