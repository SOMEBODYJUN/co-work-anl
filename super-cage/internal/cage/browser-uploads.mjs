import { randomUUID } from "node:crypto";
import { mkdir, open, rm } from "node:fs/promises";
import { basename, join } from "node:path";

export const uploadLimit = 2 * 1024 * 1024 * 1024;
export const retainedUploadTtl = 10 * 60 * 1000;
export const retainedUploadLimit = 8;
export const validFileName = (name) =>
  typeof name === "string" &&
  name.length > 0 &&
  Buffer.byteLength(name) <= 255 &&
  basename(name) === name &&
  !/[\\\x00-\x1f]/.test(name) &&
  ![".", ".."].includes(name);

export class UploadManager {
  constructor({ directory, cdp, changed = () => {}, now = () => Date.now(), retainedTtl = retainedUploadTtl,
    retainedLimit = retainedUploadLimit }) {
    this.directory = directory;
    this.cdp = cdp;
    this.changed = changed;
    this.now = now;
    this.retainedTtl = retainedTtl;
    this.retainedLimit = retainedLimit;
    this.requests = new Map();
    this.choosers = new Map();
    this.retained = new Map();
    this.retainedAt = new Map();
    this.retentionTimer = setInterval(() => this.pruneRetained(), 60_000);
    this.retentionTimer.unref?.();
  }

  pruneRetained(now = this.now()) {
    for (const [tabId, ids] of this.retained) {
      const keep = ids.filter(id => now - (this.retainedAt.get(id) ?? now) < this.retainedTtl);
      while (keep.length > this.retainedLimit) {
        const id = keep.shift();
        this.retainedAt.delete(id);
        void rm(join(this.directory, id), { recursive: true, force: true }).catch(() => {});
      }
      for (const id of ids) if (!keep.includes(id)) {
        this.retainedAt.delete(id);
        void rm(join(this.directory, id), { recursive: true, force: true }).catch(() => {});
      }
      if (keep.length) this.retained.set(tabId, keep);
      else this.retained.delete(tabId);
    }
  }

  async opened(tabId, sessionId, event) {
    if (!event.backendNodeId) return;
    this.cancelTab(tabId, false);
    // Keep only the latest input per live tab. A retry needs a fresh request
    // for the same DOM input, without exposing a CDP session or node ID.
    let chooser = this.choosers.get(tabId);
    if (!chooser || chooser.sessionId !== sessionId || chooser.frame !== event.frameId ||
        chooser.node !== event.backendNodeId) {
      chooser = { id: randomUUID(), sessionId, frame: event.frameId, node: event.backendNodeId };
      this.choosers.set(tabId, chooser);
    }
    const id = randomUUID();
    this.requests.set(id, {
      id,
      tabId,
      sessionId,
      chooserId: chooser.id,
      node: event.backendNodeId,
      multiple: event.mode === "selectMultiple",
      files: [],
      busy: false,
      kind: "chooser",
    });
    this.changed();
  }

  snapshot() {
    this.pruneRetained();
    return [...this.requests.values()].map(({ id, tabId, multiple, kind, chooserId }) => ({
      id,
      tabId,
      ...(chooserId ? { chooserId } : {}),
      multiple,
      kind,
    }));
  }

  async start(tabId, sessionId, { kind, x, y }) {
    if (!["drop", "paste"].includes(kind)) throw new Error("文件传递方式无效");
    if (kind === "drop" && ![x, y].every(v => Number.isFinite(v) && v >= 0 && v <= 1))
      throw new Error("拖入位置无效");
    this.cancelTab(tabId, false);
    const id = randomUUID();
    const request = {
      id, tabId, sessionId, kind, x, y, viewport: null, multiple: true, files: [], busy: false,
      // Insert the pending request before the first CDP await. A top-level
      // navigation can arrive during that await and must be able to cancel
      // this request before it is published as a usable drop/paste target.
      pending: true, focusObjectId: "",
    };
    this.requests.set(id, request);
    this.changed();
    let viewport = null;
    try {
      if (kind === "drop") {
        try {
          const { result } = await this.cdp("Runtime.evaluate", {
            expression: "({ width: innerWidth, height: innerHeight, scrollX, scrollY })",
            returnByValue: true,
          }, sessionId);
          const value = result?.value;
          if (value && [value.width, value.height, value.scrollX, value.scrollY].every(Number.isFinite))
            viewport = value;
        } catch {
          // A later finish still has the normalized coordinates as a fallback.
        }
      } else {
        // A paste targets the element that was focused when the transfer
        // began. Keep its remote object identity so a click in the meantime
        // cannot redirect the bytes to another input on the same page.
        const focus = await this.cdp("Runtime.evaluate", {
          expression: "document.activeElement",
          returnByValue: false,
        }, sessionId);
        request.focusObjectId = focus?.result?.objectId || "";
      }
      if (this.requests.get(id) !== request)
        throw new Error("文件接收网页已刷新或关闭，请重新拖入文件");
      request.viewport = viewport;
      request.pending = false;
      this.changed();
      return { id };
    } catch (error) {
      if (this.requests.get(id) === request) this.cancel(id);
      throw error;
    }
  }

  request(id) {
    const request = this.requests.get(id);
    if (!request)
      throw new Error("上传窗口已关闭或网页已刷新，请重新点击网页的上传按钮");
    return request;
  }

  async receive(id, name, stream) {
    const request = this.request(id);
    if (!validFileName(name)) throw new Error("文件名无效");
    if (request.busy || request.files.length >= (request.multiple ? 100 : 1))
      throw new Error("请选择允许数量的文件");
    request.busy = true;
    const directory = join(this.directory, id, randomUUID());
    const path = join(directory, name);
    let file,
      size = 0,
      accepted = false;
    try {
      await mkdir(directory, { recursive: true, mode: 0o700 });
      file = await open(path, "wx", 0o600);
      for await (const chunk of stream) {
        size += chunk.length;
        if (size > uploadLimit) throw new Error("每个文件不能超过 2 GB");
        if (this.requests.get(id) !== request) throw new Error("上传已取消");
        await file.writeFile(chunk);
      }
      await file.close();
      file = null;
      if (this.requests.get(id) !== request) throw new Error("上传已取消");
      request.files.push(path);
      accepted = true;
      return { ok: true, name, size };
    } finally {
      await file?.close();
      if (!accepted) await rm(directory, { recursive: true, force: true });
      request.busy = false;
    }
  }

  async finish(id) {
    this.pruneRetained();
    const request = this.request(id);
    if (request.pending || request.busy || !request.files.length)
      throw new Error("请先选择并传递文件");
    request.busy = true;
    try {
      if (request.kind === "chooser") {
        await this.cdp("DOM.setFileInputFiles", { backendNodeId: request.node, files: request.files }, request.sessionId);
      } else {
        if (request.kind === "paste") {
          if (!request.focusObjectId) throw new Error("文件接收位置已失去焦点，请重新粘贴");
          const focus = await this.cdp("Runtime.callFunctionOn", {
            objectId: request.focusObjectId,
            functionDeclaration: "function () { return this === document.activeElement; }",
            returnByValue: true,
          }, request.sessionId);
          if (focus?.exceptionDetails || focus?.result?.result?.value !== true)
            throw new Error("文件接收位置已改变，请重新粘贴");
        }
        const { result, exceptionDetails } = await this.cdp("Runtime.evaluate", {
          expression: `(() => {
            const e = document.activeElement, r = e?.getBoundingClientRect();
            return { width: innerWidth, height: innerHeight,
              scrollX, scrollY,
              x: r?.width ? Math.max(0, Math.min(innerWidth - 1, r.left + r.width / 2)) : innerWidth / 2,
              y: r?.height ? Math.max(0, Math.min(innerHeight - 1, r.top + r.height / 2)) : innerHeight / 2 };
          })()`, returnByValue: true,
        }, request.sessionId);
        if (exceptionDetails || !result?.value) throw new Error("无法确定文件接收位置");
        const viewport = result.value;
        const x = request.kind === "drop"
          ? Math.max(0, Math.min(viewport.width - 1,
            request.x * (request.viewport?.width || viewport.width) -
            ((viewport.scrollX || 0) - (request.viewport?.scrollX || 0))))
          : viewport.x;
        const y = request.kind === "drop"
          ? Math.max(0, Math.min(viewport.height - 1,
            request.y * (request.viewport?.height || viewport.height) -
            ((viewport.scrollY || 0) - (request.viewport?.scrollY || 0))))
          : viewport.y;
        for (const type of ["dragEnter", "dragOver", "drop"]) {
          if (this.requests.get(id) !== request) throw new Error("上传已取消");
          await this.cdp("Input.dispatchDragEvent", { type, x, y, data: { items: [], files: request.files, dragOperationsMask: 1 } }, request.sessionId);
        }
      }
      if (this.requests.get(id) !== request) throw new Error("上传已取消");
      this.requests.delete(id);
      // Chromium File objects can read lazily. Retain bytes until the document
      // is replaced or the tab closes, rather than deleting during submission.
      const retained = this.retained.get(request.tabId) || [];
      retained.push(id);
      this.retained.set(request.tabId, retained);
      this.retainedAt.set(id, this.now());
      this.pruneRetained();
      this.changed();
      return { ok: true };
    } catch (error) {
      this.cancel(id);
      throw error;
    } finally {
      if (request.focusObjectId) {
        await this.cdp("Runtime.releaseObject", { objectId: request.focusObjectId }, request.sessionId).catch(() => {});
        request.focusObjectId = "";
      }
    }
  }

  cancel(id) {
    const request = this.requests.get(id);
    if (!request) return;
    this.requests.delete(id);
    if (request.focusObjectId) {
      const objectId = request.focusObjectId;
      request.focusObjectId = "";
      void this.cdp("Runtime.releaseObject", { objectId }, request.sessionId).catch(() => {});
    }
    void rm(join(this.directory, id), { recursive: true, force: true }).catch(
      () => {},
    );
    this.changed();
  }

  cancelTab(tabId, removeRetained = true) {
    for (const request of this.requests.values())
      if (request.tabId === tabId) this.cancel(request.id);
    if (removeRetained) {
      this.choosers.delete(tabId);
      for (const id of this.retained.get(tabId) || [])
        void rm(join(this.directory, id), {
          recursive: true,
          force: true,
        }).catch(() => {});
      for (const id of this.retained.get(tabId) || []) this.retainedAt.delete(id);
      this.retained.delete(tabId);
    }
  }
}
