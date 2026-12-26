import React, { Suspense, useEffect, useLayoutEffect, useRef, useState } from "react";
import { Group, Panel, Separator } from "react-resizable-panels";
import { createPortal, flushSync } from "react-dom";
import { Columns2, Ellipsis, Globe2, Maximize2, Monitor, PanelTop } from "lucide-react";
import { ExpandSidebar } from "./pane-headers";
import { clientStorageKey } from "./client-context.mjs";
import { hasFiles } from "./image-transfer";
import { readLocal } from "./workspace-state.mjs";
import { dividerSize, desktopSplitBounds, desktopFraction, desktopLayout } from "./desktop-split.mjs";
import "./claude-desktop.css";

const apps = [
  { id: "chatgpt", name: "ChatGPT / Codex", Icon: Monitor },
  { id: "firefox", name: "Firefox", Icon: Globe2 },
];

function SplitButton({ disabled, onClick }) {
  const label = "并排显示 ChatGPT / Codex 和 Firefox";
  return <button type="button" className="desktop-split-button" aria-label={label}
    title={label} disabled={disabled} onClick={onClick}>
    <Columns2 size={15} aria-hidden="true" /><span>并排显示</span>
  </button>;
}

// The group stays mounted even when one surface is maximized. Reparenting a
// viewer would reconnect its guest and lose input focus on every layout change.
function useDesktopPanels(host, enabled, onFocusActive, onReleaseKeys) {
  const columnsKey = clientStorageKey("cage-desktop-fraction");
  const rowsKey = clientStorageKey("cage-desktop-stacked-fraction");
  const groupRef = useRef(null);
  const grip = useRef(null);
  const preferred = useRef({});
  const [bounds, setBounds] = useState({ width: 0, height: 0, headerHeight: 0 });
  const { stacked, rowFloor, min } = desktopSplitBounds(bounds);
  const key = stacked ? rowsKey : columnsKey;
  const drag = useRef(null);
  const callbacks = useRef(null);

  useLayoutEffect(() => {
    if (!enabled) return;
    const element = host.current;
    const header = element.querySelector(".desktop-workspace-bar");
    const measure = () => {
      const { width, height } = element.getBoundingClientRect();
      const headerHeight = header.getBoundingClientRect().height;
      if (width && height) setBounds(last =>
        last.width === width && last.height === height && last.headerHeight === headerHeight
          ? last : { width, height, headerHeight });
    };
    const observer = new ResizeObserver(measure);
    observer.observe(element);
    observer.observe(header);
    measure();
    return () => observer.disconnect();
  }, [enabled]);

  // Keep separate horizontal and vertical preferences. Snapping the window
  // narrower may clamp the visible share but must not overwrite either.
  useLayoutEffect(() => {
    if (!enabled || !bounds.width) return;
    preferred.current[key] ??= readLocal(key, 0.5);
    if (drag.current) grip.current?.dispatchEvent(new PointerEvent("pointercancel", {
      pointerId: drag.current.id, bubbles: true,
    }));
    groupRef.current.setLayout(desktopLayout(preferred.current[key], min));
    if (stacked && bounds.height < 2 * rowFloor + dividerSize)
      host.current.scrollTop = host.current.querySelector('#desktop-panel-firefox[data-focused="true"]') ? rowFloor + dividerSize : 0;
  }, [enabled, bounds, key, min, stacked, rowFloor]);

  const save = fraction => {
    preferred.current[key] = fraction;
    try { localStorage.setItem(key, JSON.stringify(fraction)); } catch { /* Session only. */ }
  };
  const reset = () => {
    groupRef.current.setLayout(desktopLayout(0.5, min));
    save(0.5);
  };

  callbacks.current = { onFocusActive, onReleaseKeys, key };
  // Capture focus before the library focuses the separator. Only a drag
  // started from a guest should return there; keyboard navigation stays put.
  useLayoutEffect(() => {
    if (!enabled) return;
    const start = event => {
      if (event.target !== grip.current || event.button || !event.isPrimary) return;
      const restore = Boolean(document.activeElement?.closest(".remote-view"));
      if (restore) callbacks.current.onReleaseKeys();
      const key = callbacks.current.key;
      drag.current = { id: event.pointerId, restore, layout: groupRef.current.getLayout(),
        key, saved: preferred.current[key] };
    };
    const end = event => {
      const current = drag.current;
      if (!current || event.pointerId !== current.id) return;
      drag.current = null;
      // Pointer release can blur the handle first. Never steal focus from
      // a dialog or another input opened during the drag.
      if (current.restore && (document.activeElement === grip.current || document.activeElement === document.body)) callbacks.current.onFocusActive();
    };
    const cancel = event => {
      const current = drag.current;
      if (!current || (event.type === "pointercancel" && event.pointerId !== current.id)) return;
      drag.current = null;
      if (event.type !== "pointercancel") grip.current?.dispatchEvent(new PointerEvent("pointercancel", { bubbles: true, pointerId: current.id }));
      groupRef.current?.setLayout(current.layout);
      // A snap or a cancelled gesture must not replace a previously
      // saved wider layout with its clamped size.
      preferred.current[current.key] = current.saved;
      try { localStorage.setItem(current.key, JSON.stringify(current.saved)); } catch { /* Session only. */ }
    };
    window.addEventListener("pointerdown", start, true);
    window.addEventListener("pointerup", end);
    window.addEventListener("pointercancel", cancel, true);
    window.addEventListener("blur", cancel);
    window.addEventListener("cage-window-deactivated", cancel);
    return () => {
      drag.current = null;
      window.removeEventListener("pointerdown", start, true);
      window.removeEventListener("pointerup", end);
      window.removeEventListener("pointercancel", cancel, true);
      window.removeEventListener("blur", cancel);
      window.removeEventListener("cage-window-deactivated", cancel);
    };
  }, [enabled]);

  const group = {
    groupRef, disabled: !enabled, orientation: stacked ? "vertical" : "horizontal",
    resizeTargetMinimumSize: { coarse: 10, fine: 10 },
    style: { minHeight: enabled && stacked ? 2 * rowFloor + dividerSize : 0 },
    onLayoutChanged(layout, meta) {
      if (enabled && meta.isUserInteraction)
        save(desktopFraction(layout.chatgpt / 100, min));
    },
  };
  const separator = enabled && <Separator elementRef={grip} className="desktop-divider"
    aria-label={stacked ? "调整上下应用高度" : "调整左右应用宽度"}
    style={{ flexBasis: dividerSize }} disableDoubleClick onDoubleClick={reset}
    title="拖动或用方向键调整大小，双击或按 Enter 恢复等分，按 Esc 取消拖动"
    onKeyDownCapture={event => {
      if (event.altKey || event.ctrlKey || event.metaKey) return;
      if (event.key === "Enter") { event.preventDefault(); reset(); }
      if (event.key === "Escape") {
        event.preventDefault();
        if (drag.current) event.currentTarget.dispatchEvent(new PointerEvent("pointercancel", {
          pointerId: drag.current.id, bubbles: true,
        }));
        onFocusActive();
      }
    }} />;
  return { group, separator, stacked, minSize: String(min * 100) + "%" };
}

export function DesktopWorkspace({ active, visible = true, externalFocus = false, split, compact = false, onTools, compactControls, onSplit, onSelect, onBrowser, onFocusActive, onReleaseKeys, sidebarCollapsed, onExpand, fallback, children }) {
  const [visited, setVisited] = useState(() => new Set([active]));
  const [commands, setCommands] = useState(null);
  const [gptCommands, setGPTCommands] = useState(null);
  const [firefoxCommands, setFirefoxCommands] = useState(null);
  const host = useRef(null);
  const panels = useDesktopPanels(host, visible && split, onFocusActive, onReleaseKeys);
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
    // A layout button disappears on maximize/restore. The running guest
    // stays mounted, so a connection change won't return its keyboard.
    if (visible && document.activeElement === document.body) onFocusActive();
  }, [active, visible, split]);

  const switchWithKeyboard = (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (event.key === "Escape") {
      event.preventDefault();
      onFocusActive();
      return;
    }
    const vertical = host.current?.dataset.stacked === "true";
    if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key) &&
        !(vertical && ["ArrowUp", "ArrowDown"].includes(event.key))) return;
    event.preventDefault();
    const first = event.key === "Home" || (event.key !== "End" && active === "firefox");
    const next = apps[first ? 0 : 1].id;
    host.current?.querySelector(`#desktop-tab-${next}`)?.focus();
    if (!split && next !== active) onSelect(next);
  };

  const focusTabs = (event) => {
    if (compact || event.code !== "F6" || !event.ctrlKey || !event.shiftKey || event.altKey || event.metaKey ||
      event.nativeEvent.isComposing || !event.target.closest(".remote-view")) return;
    event.preventDefault();
    event.stopPropagation();
    onReleaseKeys();
    host.current?.querySelector(`#desktop-tab-${active}`)?.focus();
  };

  const expand = sidebarCollapsed && <ExpandSidebar onClick={onExpand} />;
  const browser = onBrowser && <button type="button" className="desktop-workspace-browser-link" onClick={onBrowser}
    aria-label="返回浏览器" title="返回浏览器"><PanelTop size={15} aria-hidden="true" /><span>浏览器</span></button>;
  const toggleFromTitleBar = (event, id) => {
    // Double clicking commands, tabs or anything in a popup is never a
    // layout gesture. Only unused title bar space acts as a window caption.
    if (event.target === event.currentTarget || event.target.matches(".desktop-workspace-tabs, .desktop-workspace-commands"))
      onSplit(id, !split);
  };
  return <div className="desktop-workspace" hidden={!visible} ref={host} onKeyDownCapture={focusTabs}
    data-split={split} data-stacked={panels.stacked}>
    {compact ? <header className="chrome desktop-workspace-bar desktop-compact-bar" aria-label="Cage 辅助工具">
      {active === "firefox" && <button type="button" onClick={() => onSelect("chatgpt")}><Monitor size={15} />返回 Codex</button>}
      <button type="button" onClick={onTools}>Cage 工具</button>
      <div className="desktop-workspace-commands" ref={setCommands}>{compactControls}</div>
    </header> : !split && <header className="chrome desktop-workspace-bar" onDoubleClick={event => toggleFromTitleBar(event, active)}>
      {expand}
      <div className="desktop-workspace-tabs" role="tablist" aria-label="桌面应用" title="双击空白处恢复并排显示" onKeyDown={switchWithKeyboard}>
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
    <Group {...panels.group}>
      {apps.map(({ id, name, Icon }) => {
        const shown = split || active === id;
        const focused = visible && active === id && !externalFocus;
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
          if (!visible || focused || !event.currentTarget.contains(event.target) ||
            event.target.closest(".sidebar-expand, .desktop-workspace-browser-link")) return;
          if (event.type === "pointerdown") flushSync(() => onSelect(id));
          else onSelect(id);
        };
        return <React.Fragment key={id}>
          {!first && panels.separator}
          <Panel id={id} hidden={!shown} minSize={panels.minSize} style={{ display: "flex", overflow: "hidden" }}>
            <div id={`desktop-panel-${id}`} className="desktop-app-panel" role={split || compact ? "group" : "tabpanel"}
              aria-label={compact ? name : undefined} aria-labelledby={compact ? undefined : `desktop-tab-${id}`} hidden={!shown} data-focused={focused}
              onPointerDownCapture={activate} onFocusCapture={activate}
              onDragOverCapture={acceptDrop} onDropCapture={acceptDrop}>
              {split && <header className="chrome desktop-workspace-bar" onDoubleClick={event => toggleFromTitleBar(event, id)}>
                {first && expand}
                <div className="desktop-workspace-tabs" title={`双击空白处单独显示 ${name}`}>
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
          </Panel>
        </React.Fragment>;
      })}
    </Group>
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
