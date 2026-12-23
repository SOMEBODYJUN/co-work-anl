import React, { useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Paperclip } from "lucide-react";
import { Modal } from "./modal";
import { writeClipboard } from "./api";
import { clientStorageKey } from "./client-context.mjs";

// Keep only transfer metadata in this window. A receipt confirms delivery
// to the guest, not that a particular process read a file or ran a command.
function restore(key) {
  try {
    const entries = JSON.parse(sessionStorage.getItem(key));
    if (Array.isArray(entries)) return entries.slice(0, 20).filter(item =>
      typeof item?.terminal === "string" && typeof item.workspace === "string" &&
      Number.isFinite(item.time) && Array.isArray(item.files) && item.files.length &&
      item.files.every(file => typeof file?.path === "string" && typeof file.name === "string" &&
        (file.bytes == null || Number.isFinite(file.bytes))));
  } catch { /* Session storage may be disabled. */ }
  return [];
}

export function useTerminalReceipts(tabs) {
  const key = clientStorageKey("cage-file-receipts");
  const [entries, setEntries] = useState(() => restore(key));
  const previous = useRef(tabs);
  useEffect(() => {
    const live = new Set(tabs.map(t => t.id));
    const closed = new Set(previous.current.filter(t => !live.has(t.id)).map(t => t.id));
    previous.current = tabs;
    if (closed.size) setEntries(list => list.filter(item => !closed.has(item.terminal)));
  }, [tabs]);
  useEffect(() => {
    try {
      if (entries.length) sessionStorage.setItem(key, JSON.stringify(entries));
      else sessionStorage.removeItem(key);
    } catch { /* A failed write must not block terminal input. */ }
  }, [key, entries]);
  return {
    add(tab, paths, files) {
      if (!paths.length || !tab.workspace || tab.terminalKind?.endsWith("-login")) return;
      const item = {
        terminal: tab.id, workspace: tab.workspace, time: Date.now(),
        files: paths.map((path, i) => ({
          name: files?.[i]?.name || path.split(/[\\/]/).at(-1),
          bytes: files?.[i]?.size, path,
        })),
      };
      setEntries(list => [item, ...list].slice(0, 20));
    },
    forTab: tab => entries.filter(item => item.terminal === tab.id && item.workspace === tab.workspace),
    clear: tab => setEntries(list => list.filter(item => item.terminal !== tab.id)),
  };
}

export function ReceiptButton({ entries, clear }) {
  const [open, setOpen] = useState(false);
  const [notice, setNotice] = useState("");
  if (!entries.length) return null;
  const copy = async entry => {
    try {
      await writeClipboard(JSON.stringify({ ...entry, time: new Date(entry.time).toISOString() }, null, 2));
      setNotice("已复制这批附件的清单");
    } catch {
      setNotice("复制失败，可以选中路径手动复制");
    }
  };
  return <>
    <button className="icon-button" aria-label="查看附件清单" title="查看附件清单" aria-haspopup="dialog"
      onClick={() => { setNotice(""); setOpen(true); }}><Paperclip size={16} /></button>
    {open && createPortal(<Modal title="本终端附件清单" onClose={() => setOpen(false)}
      footer={<><span role="status">{notice}</span><button onClick={() => { setOpen(false); clear(); }}>清空本终端记录</button></>}>
      <div className="modal-body terminal-receipts">
        <strong>{entries[0].workspace}</strong>
        <p>本窗口保留最近 20 批传到客机的文件信息。清空记录会保留文件。</p>
        {entries.map((entry, i) => <section key={i}>
          <div>
            <time>{new Date(entry.time).toLocaleString()}</time>
            <span>{entry.files.length} 个文件</span>
            <button className="text-button" onClick={() => copy(entry)}>复制本批清单</button>
          </div>
          <ol>{entry.files.map((file, j) => <li key={j}>
            <strong>{file.name}</strong>{file.bytes != null && <small> · {file.bytes.toLocaleString()} 字节</small>}
            <code>{file.path}</code>
          </li>)}</ol>
        </section>)}
      </div>
    </Modal>, document.body)}
  </>;
}
