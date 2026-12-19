import React, { useEffect, useRef } from "react";
import { X } from "lucide-react";
import { useBackDismiss } from "./web-shell.mjs";

// A bottom sheet on phones, a centered card on wide screens.
export function Sheet({ open = true, title, onClose, children, actions, className = "", full = false }) {
  const panel = useRef(null);
  const previousFocus = useRef(null);
  useBackDismiss(open, onClose);
  useEffect(() => {
    const dialog = panel.current;
    if (!dialog) return;
    if (open && !dialog.open) {
      previousFocus.current = document.activeElement;
      dialog.showModal();
      requestAnimationFrame(() => {
        dialog.querySelector('button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])')?.focus({ preventScroll: true });
        if (!dialog.contains(document.activeElement)) dialog.querySelector(".sheet-content")?.focus({ preventScroll: true });
      });
    }
    if (!open && dialog.open) {
      dialog.close();
      const restore = previousFocus.current;
      previousFocus.current = null;
      requestAnimationFrame(() => restore?.isConnected && restore.focus({ preventScroll: true }));
    }
    return () => {
      if (!dialog.open) return;
      dialog.close();
      const restore = previousFocus.current;
      previousFocus.current = null;
      requestAnimationFrame(() => restore?.isConnected && restore.focus({ preventScroll: true }));
    };
  }, [open]);
  return <dialog ref={panel} className={"sheet" + (full ? " full" : "") + (className ? " " + className : "")} aria-label={title} aria-modal="true" data-browser-dialog
    onCancel={(event) => { event.preventDefault(); onClose?.(); }}
    onClick={(event) => { if (event.target === panel.current) onClose?.(); }}>
    <div className="sheet-body">
      <header className="sheet-head"><h2>{title}</h2>{onClose && <button type="button" className="icon-button" aria-label="关闭" onClick={onClose}><X size={19} /></button>}</header>
      <div className="sheet-content" tabIndex={-1}>{children}</div>
      {actions && <footer className="sheet-actions">{actions}</footer>}
    </div>
  </dialog>;
}

export function Confirm({ title, children, confirm, danger, busy, onConfirm, onCancel }) {
  return <Sheet title={title} onClose={busy ? undefined : onCancel} className="confirm"
    actions={<>
      <button type="button" className="action secondary" disabled={busy} onClick={onCancel}>取消</button>
      <button type="button" className={"action " + (danger ? "danger" : "primary")} disabled={busy} onClick={onConfirm}>{confirm}</button>
    </>}>
    <div className="confirm-text">{children}</div>
  </Sheet>;
}
