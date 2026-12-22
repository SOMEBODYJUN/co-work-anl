import React, { Suspense, useEffect, useLayoutEffect, useRef, useState } from "react";
import { createPortal, flushSync } from "react-dom";
import { Columns2, Ellipsis, Globe2, Maximize2, Monitor, PanelTop } from "lucide-react";
import { ExpandSidebar } from "./pane-headers";
import { clientStorageKey } from "./client-context.mjs";
import { hasFiles } from "./image-transfer";
import { readLocal } from "./workspace-state.mjs";
import "./claude-desktop.css";

const apps = [
  { id: "chatgpt", name: "ChatGPT / Codex", Icon: Monitor },
  { id: "firefox", name: "Firefox", Icon: Globe2 },
];

const divider = 8;
const minWidth = 360;
const clamp = (value, min) => Math.min(1 - min, Math.max(min, value));

function SplitButton({ disabled, onClick }) {
  const label = "并排显示 ChatGPT / Codex 和 Firefox";
  return <button type="button" className="desktop-split-button" aria-label={label}
    title={label} disabled={disabled} onClick={onClick}>
    <Columns2 size={15} aria-hidden="true" /><span>并排显示</span>
  </button>;
}

// Keep the preferred proportion when a smaller window forces a tighter limit.
// Narrow windows stack the two live displays instead of squeezing the toolbars.
function useDesktopDivider(host, enabled) {
  const key = clientStorageKey("cage-desktop-fraction");
  const [preferred, setPreferred] = useState(() => {
    const value = readLocal(key, 0.5);
    return Number.isFinite(value) ? clamp(value, 0.25) : 0.5;
  });
  const [bounds, setBounds] = useState({ width: 0, height: 0 });
  const drag = useRef(null);
  useLayoutEffect(() => {
    if (!enabled) return;
    const element = host.current;
    const measure = () => setBounds({ width: element.clientWidth, height: element.clientHeight });
    const observer = new ResizeObserver(measure);
    observer.observe(element);
    measure();
    return () => {
      drag.current = null;
      observer.disconnect();
    };
  }, [enabled, host]);

  const stacked = bounds.width < 2 * minWidth + divider;
  const extent = Math.max(1, (stacked ? bounds.height : bounds.width) - divider);
  const min = Math.min(0.5, Math.max(0.25, (stacked ? 200 : minWidth) / extent));
  const fraction = clamp(preferred, min);
  const save = value => {
    setPreferred(value);
    try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* Keep the in-memory layout. */ }
  };
  const position = event => stacked ? event.clientY : event.clientX;
  const finish = event => {
    if (drag.current?.id !== event.pointerId) return;
    save(drag.current.value);
    drag.current = null;
  };
  const handle = <div className="desktop-divider" role="separator" tabIndex={0}
    aria-label={stacked ? "调整上下应用高度" : "调整左右应用宽度"} aria-controls="desktop-panel-chatgpt desktop-panel-firefox"
    aria-orientation={stacked ? "horizontal" : "vertical"} aria-valuemin={Math.round(min * 100)}
    aria-valuemax={Math.round((1 - min) * 100)} aria-valuenow={Math.round(fraction * 100)}
    title="拖动或用方向键调整大小，双击恢复等分"
    onPointerDown={event => {
      if (event.button !== 0 || drag.current) return;
      event.currentTarget.focus();
      event.currentTarget.setPointerCapture(event.pointerId);
      drag.current = { id: event.pointerId, start: position(event), fraction, value: fraction };
    }}
    onPointerMove={event => {
      const current = drag.current;
      if (current?.id !== event.pointerId) return;
      current.value = clamp(current.fraction + (position(event) - current.start) / extent, min);
      setPreferred(current.value);
    }}
    onPointerUp={finish} onLostPointerCapture={finish} onDoubleClick={() => save(0.5)}
    onKeyDown={event => {
      if (event.altKey || event.ctrlKey || event.metaKey) return;
      const values = { [stacked ? "ArrowUp" : "ArrowLeft"]: fraction - 0.05,
        [stacked ? "ArrowDown" : "ArrowRight"]: fraction + 0.05, Home: min, End: 1 - min, Enter: 0.5 };
      if (!Object.hasOwn(values, event.key)) return;
      event.preventDefault();
      save(clamp(values[event.key], min));
    }} />;
  const tracks = `${fraction}fr ${divider}px ${1 - fraction}fr`;
  return { handle, stacked, style: stacked ? { gridTemplateRows: tracks } : { gridTemplateColumns: tracks } };
}

export function DesktopWorkspace({ active, visible = true, split, onSplit, onSelect, onBrowser, onFocusActive, onReleaseKeys, sidebarCollapsed, onExpand, fallback, children }) {
  const [visited, setVisited] = useState(() => new Set([active]));
  const [commands, setCommands] = useState(null);
  const [gptCommands, setGPTCommands] = useState(null);
  const [firefoxCommands, setFirefoxCommands] = useState(null);
  const host = useRef(null);
  const { handle, stacked, style } = useDesktopDivider(host, visible && split);
  const [busyApp, setBusyApp] = useState("");
  const owner = useRef("");
  // The workbench publishes only its latest job. Claim synchronously before
  // POST and hold until the final status is observed. The sibling can still
  // show its live session and retry auto-start on release.
  const jobsFor = id => ({
    blocked: Boolean(busyApp && busyApp !== id),
    claim() {
      if (owner.current) return false;
      owner.current = id;
      setBusyApp(id);
      return true;
    },
    release() {
      if (owner.current !== id) return;
      owner.current = "";
      setBusyApp("");
    },
  });
  useEffect(() => {
    if (split && visited.size < apps.length) setVisited(new Set(apps.map(app => app.id)));
    else if (!visited.has(active)) setVisited(new Set([...visited, active]));
  }, [active, visited, split]);
  useLayoutEffect(() => {
    const input = document.activeElement;
    if (host.current?.contains(input) && input.closest('.desktop-app-panel[data-focused="false"] .remote-view'))
      input.blur();
  }, [active, visible]);

  const switchWithKeyboard = (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
    event.preventDefault();
    const first = event.key === "Home" || (event.key !== "End" && active === "firefox");
    const next = apps[first ? 0 : 1].id;
    host.current?.querySelector(`#desktop-tab-${next}`)?.focus();
    if (!split && next !== active) onSelect(next);
  };

  const focusTabs = (event) => {
    if (event.code !== "F6" || !event.ctrlKey || !event.shiftKey || event.altKey || event.metaKey ||
      event.nativeEvent.isComposing || !event.target.closest(".remote-view")) return;
    event.preventDefault();
    event.stopPropagation();
    onReleaseKeys();
    host.current?.querySelector(`#desktop-tab-${active}`)?.focus();
  };

  const expand = sidebarCollapsed && <ExpandSidebar onClick={onExpand} />;
  const browser = onBrowser && <button type="button" className="desktop-workspace-browser-link" onClick={onBrowser}
    aria-label="返回浏览器" title="返回浏览器"><PanelTop size={15} aria-hidden="true" /><span>浏览器</span></button>;
  return <div className="desktop-workspace" hidden={!visible} ref={host} onKeyDownCapture={focusTabs}
    data-split={split} data-stacked={split && stacked} style={split ? style : undefined}>
    {!split && <header className="chrome desktop-workspace-bar">
      {expand}
      <div className="desktop-workspace-tabs" role="tablist" aria-label="桌面应用" onKeyDown={switchWithKeyboard}>
        {apps.map(({ id, name, Icon }) => <button key={id} id={`desktop-tab-${id}`} type="button" role="tab"
          aria-selected={id === active} aria-label={name} aria-controls={`desktop-panel-${id}`} tabIndex={id === active ? 0 : -1}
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
        <SplitButton onClick={() => onSplit(active, true)} />
        {browser}
      </div>
    </header>}
    {apps.map(({ id, name, Icon }) => {
      const shown = split || active === id;
      const focused = visible && active === id;
      const first = id === "chatgpt";
      const target = split ? (first ? gptCommands : firefoxCommands) : commands;
      const acceptDrop = event => {
        // A native file drag has no pointerdown in this window. Enable the
        // drop without taking focus on hover, then let RemoteView handle it.
        if (!first || !visible || !split || focused || !event.target.closest(".remote-view .remote-canvas") ||
          !event.currentTarget.contains(event.target) || !hasFiles(event.dataTransfer)) return;
        event.preventDefault();
        if (event.type === "drop") flushSync(() => onSelect(id));
        else event.dataTransfer.dropEffect = "copy";
      };
      const activate = event => {
        // Ignore portals such as the download dialog. The clicked pane must
        // own input before this event reaches its native noVNC/IME listeners.
        if (!split || focused || !event.currentTarget.contains(event.target)) return;
        if (event.type === "pointerdown") flushSync(() => onSelect(id));
        else onSelect(id);
      };
      return <React.Fragment key={id}>
        {split && !first && handle}
        <div id={`desktop-panel-${id}`} className="desktop-app-panel" role={split ? "group" : "tabpanel"}
          aria-labelledby={`desktop-tab-${id}`} hidden={!shown} data-focused={focused}
          onPointerDownCapture={activate} onFocusCapture={activate}
          onDragOverCapture={acceptDrop} onDropCapture={acceptDrop}>
          {split && <header className="chrome desktop-workspace-bar">
            {first && expand}
            <div className="desktop-workspace-tabs">
              <button type="button" id={`desktop-tab-${id}`} aria-label={name} aria-pressed={focused} aria-keyshortcuts="Control+Shift+F6"
                title={`${name}（Ctrl+Shift+F6 返回切换栏）`} onKeyDown={switchWithKeyboard} onClick={onFocusActive}>
                <Icon size={15} aria-hidden="true" /><span>{name}</span>
              </button>
            </div>
            <div className="desktop-workspace-commands" ref={first ? setGPTCommands : setFirefoxCommands}>
              {!first && browser}
              <button type="button" className="desktop-expand-button" aria-label={`单独显示 ${name}`} title={`单独显示 ${name}`} onClick={() => onSplit(id, false)}>
                <Maximize2 size={15} aria-hidden="true" /><span>单独显示</span>
              </button>
            </div>
          </header>}
          <div className="desktop-panel-content">
            {(shown || visited.has(id)) && <Suspense fallback={fallback}>
              {children(id, visible && shown, target, jobsFor(id))}
            </Suspense>}
          </div>
        </div>
      </React.Fragment>;
    })}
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
    <SplitButton disabled={disabled} onClick={() => onSelect("split")} />
  </nav>;
}

export function DesktopCommands({ target, quick, children, label = "更多操作" }) {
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
      <summary ref={trigger} aria-label={label} title={label}><Ellipsis size={18} aria-hidden="true" /></summary>
      <div className="desktop-workspace-more-items" onClick={event => {
        if (event.target.closest("button")) close();
      }}>{children}</div>
    </details>
  </>, target);
}
