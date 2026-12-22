import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, readFile, rm, stat } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Readable } from "node:stream";
import { UploadManager } from "./browser-uploads.mjs";

async function fixture(t, multiple = true) {
  const directory = await mkdtemp(join(tmpdir(), "cage-uploads-"));
  t.after(() => rm(directory, { recursive: true, force: true }));
  const calls = [];
  const manager = new UploadManager({
    directory,
    cdp: async (...args) => calls.push(args),
  });
  await manager.opened("tab-1", "session-1", {
    backendNodeId: 42,
    mode: multiple ? "selectMultiple" : "selectSingle",
  });
  return { manager, directory, calls, id: manager.snapshot()[0].id };
}

test("a new chooser request retains its input identity only within one document", async (t) => {
  const { manager } = await fixture(t);
  const [first] = manager.snapshot();
  const reopen = async (node) => {
    await manager.opened("tab-1", "session-1", { backendNodeId: node, mode: "selectMultiple" });
    return manager.snapshot()[0];
  };
  manager.cancel(first.id);
  const retry = await reopen(42);
  assert.ok(first.chooserId);
  assert.equal(retry.chooserId, first.chooserId);
  assert.notEqual(retry.id, first.id);
  const changed = await reopen(43);
  assert.notEqual(changed.chooserId, retry.chooserId);
  manager.cancelTab("tab-1");
  assert.notEqual((await reopen(43)).chooserId, changed.chooserId);
});

test("binary files retain their names and bytes, and only the original input receives them", async (t) => {
  const f = await fixture(t);
  const bytes = Buffer.from([0, 255, 27, 99, 0]);
  await f.manager.receive(
    f.id,
    "参考视频.mp4",
    Readable.from([bytes.subarray(0, 2), bytes.subarray(2)]),
  );
  await f.manager.receive(f.id, "empty.txt", Readable.from([]));
  await f.manager.finish(f.id);
  assert.equal(f.calls[0][0], "DOM.setFileInputFiles");
  assert.equal(f.calls[0][1].backendNodeId, 42);
  assert.equal(f.calls[0][2], "session-1");
  const [file, empty] = f.calls[0][1].files;
  assert.deepEqual(await readFile(file), bytes);
  assert.equal((await stat(file)).mode & 0o777, 0o600);
  assert.equal((await readFile(empty)).length, 0);
  assert.deepEqual(f.manager.snapshot(), []);
  assert.equal(f.manager.retained.get("tab-1").length, 1);
});

test("cancel during a stream refuses the rest and never assigns partial files", async (t) => {
  const f = await fixture(t);
  async function* chunks() {
    yield Buffer.from("partial");
    f.manager.cancel(f.id);
    yield Buffer.from("discarded");
  }
  await assert.rejects(f.manager.receive(f.id, "video.mp4", chunks()), /取消/);
  await assert.rejects(f.manager.finish(f.id), /关闭/);
  assert.deepEqual(f.calls, []);
});

test("a stale chooser and traversal names cannot select arbitrary files", async (t) => {
  const f = await fixture(t, false);
  for (const name of ["../secret", "a/b", "a\\b", "..", "a\u0000b"]) {
    await assert.rejects(
      f.manager.receive(f.id, name, Readable.from([Buffer.from("data")])),
      /文件名/,
    );
  }
  await f.manager.receive(f.id, "one.txt", Readable.from([Buffer.from("one")]));
  await assert.rejects(
    f.manager.receive(f.id, "two.txt", Readable.from([])),
    /数量/,
  );
  f.manager.cancelTab("tab-1");
  await assert.rejects(f.manager.finish(f.id), /关闭/);
  assert.deepEqual(f.calls, []);
});

test("a removed DOM input produces a recoverable cancellation", async (t) => {
  const f = await fixture(t);
  await f.manager.receive(f.id, "one.txt", Readable.from([Buffer.from("one")]));
  f.manager.cdp = async () => {
    throw new Error("Node no longer exists");
  };
  await assert.rejects(f.manager.finish(f.id), /Node/);
  assert.deepEqual(f.manager.snapshot(), []);
});

test("drop coordinates follow page scrolling while the upload is being selected", async (t) => {
  const directory = await mkdtemp(join(tmpdir(), "cage-uploads-drop-"));
  t.after(() => rm(directory, { recursive: true, force: true }));
  const calls = [];
  const manager = new UploadManager({
    directory,
    cdp: async (...args) => {
      calls.push(args);
      if (args[0] === "Runtime.evaluate" && calls.length === 1)
        return { result: { value: { width: 100, height: 100, scrollX: 0, scrollY: 10 } } };
      if (args[0] === "Runtime.evaluate")
        return { result: { value: { width: 100, height: 100, scrollX: 0, scrollY: 30, x: 50, y: 50 } } };
      return {};
    },
  });
  const { id } = await manager.start("tab-1", "session-1", { kind: "drop", x: 0.5, y: 0.5 });
  await manager.receive(id, "one.txt", Readable.from([Buffer.from("one")]));
  await manager.finish(id);
  const drops = calls.filter(([method, params]) => method === "Input.dispatchDragEvent" && params.type === "drop");
  assert.equal(drops.length, 1);
  assert.equal(drops[0][1].x, 50);
  assert.equal(drops[0][1].y, 30);
});

test("a navigation during drop setup cancels the pending request", async (t) => {
  const directory = await mkdtemp(join(tmpdir(), "cage-uploads-navigation-"));
  t.after(() => rm(directory, { recursive: true, force: true }));
  let manager;
  manager = new UploadManager({
    directory,
    cdp: async () => {
      manager.cancelTab("tab-1", false);
      return { result: { value: { width: 100, height: 100, scrollX: 0, scrollY: 0 } } };
    },
  });
  await assert.rejects(
    manager.start("tab-1", "session-1", { kind: "drop", x: 0.5, y: 0.5 }),
    /刷新或关闭/,
  );
  assert.deepEqual(manager.snapshot(), []);
});

test("paste refuses a changed focus target before dispatch", async (t) => {
  const directory = await mkdtemp(join(tmpdir(), "cage-uploads-focus-"));
  t.after(() => rm(directory, { recursive: true, force: true }));
  const calls = [];
  const manager = new UploadManager({
    directory,
    cdp: async (method, params) => {
      calls.push([method, params]);
      if (method === "Runtime.evaluate" && params.returnByValue === false)
        return { result: { objectId: "focus-1" } };
      if (method === "Runtime.callFunctionOn")
        return { result: { result: { value: false } } };
      return { result: { value: { width: 100, height: 100, scrollX: 0, scrollY: 0, x: 50, y: 50 } } };
    },
  });
  const { id } = await manager.start("tab-1", "session-1", { kind: "paste" });
  await manager.receive(id, "one.txt", Readable.from([Buffer.from("one")]));
  await assert.rejects(manager.finish(id), /接收位置已改变/);
  assert.equal(calls.some(([method]) => method === "Input.dispatchDragEvent"), false);
  assert.equal(calls.at(-1)[0], "Runtime.releaseObject");
});

test("retained upload bytes expire and remain bounded per tab", async (t) => {
  const directory = await mkdtemp(join(tmpdir(), "cage-uploads-retained-"));
  t.after(() => rm(directory, { recursive: true, force: true }));
  let now = 1_000;
  const manager = new UploadManager({
    directory,
    now: () => now,
    retainedTtl: 100,
    retainedLimit: 1,
    cdp: async () => ({}),
  });
  async function complete(tab, name) {
    await manager.opened(tab, `session-${tab}`, { backendNodeId: tab, mode: "selectMultiple" });
    const id = manager.snapshot()[0].id;
    await manager.receive(id, name, Readable.from([Buffer.from(name)]));
    await manager.finish(id);
    return id;
  }
  const first = await complete("tab-1", "one.txt");
  const firstPath = join(directory, first, "");
  await complete("tab-2", "two.txt");
  assert.equal(manager.retained.get("tab-1").length, 1);
  now += 101;
  manager.snapshot();
  await new Promise(resolve => setTimeout(resolve, 20));
  assert.equal(manager.retained.has("tab-1"), false);
  assert.equal(manager.retained.has("tab-2"), false);
  await assert.rejects(stat(firstPath));
});
