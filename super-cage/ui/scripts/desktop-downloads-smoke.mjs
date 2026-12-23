import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const id = "ef88f909-6ac3-4839-b45d-a9569f34d4ab";
const manualID = "db622d95-3977-4d8a-9b38-15987db4eb2f";
const destination = { id: manualID, name: "报告.pdf", path: "/Users/test/Downloads/报告.pdf" };
let downloads = [], saved = [], calls = [];
const fixture = await createWorkbench({
  beforeNavigate: async page => {
    await page.addInitScript(() => {
      window.testDownloadMessages = [];
      new MutationObserver(() => {
        const message = document.querySelector(".toast")?.textContent;
        if (message && window.testDownloadMessages.at(-1) !== message)
          window.testDownloadMessages.push(message);
      }).observe(document, { childList: true, subtree: true, characterData: true });
    });
  },
  nativeRequest: async (body) => {
  if (["saveBrowserDownload", "browserDownloadAction"].includes(body.action)) calls.push(body);
  if (body.action === "saveBrowserDownload" && body.id === manualID) {
    saved = [destination];
    return destination;
  }
  if (body.action === "saveBrowserDownload") return { canceled: true };
  return { ok: true };
} });
const { browser, page, state, errors } = fixture;
await page.route("**/api/input/files/desktop/requests", (route) => route.fulfill({ json: { uploads: [], downloads } }));
let holdRead = false, pendingRead;
await page.route("**/api/browser/files/saved", (route) => {
  if (holdRead) {
    holdRead = false;
    pendingRead = route;
    return;
  }
  return route.fulfill({ json: saved });
});
await page.route("**/api/chatgpt-desktop**", (route) => route.fulfill({
  json: { installed: true, running: true, managed: true },
}));
let retries = 0;
await page.route("**/api/input/files/download-retry", async (route) => {
  assert.deepEqual(route.request().postDataJSON(), { id, target: "desktop" });
  retries++;
  await route.fulfill({ json: { ok: true } });
});
const waitFor = async (predicate) => {
  // The desktop file broker polls every ten seconds while a browser is active.
  for (let count = 0; count < 300; count++) {
    if (predicate()) return;
    await new Promise((resolve) => setTimeout(resolve, 50));
  }
  throw new Error("Desktop download UI did not reach expected state");
};
try {
  state.status.ready = true;
  state.status.vm_running = true;
  await page.reload();
  await page.getByRole("button", { name: "打开浏览器", exact: true }).click();
  await page.getByRole("button", { name: "浏览器下载", exact: true }).waitFor();
  // A tiny export can finish between polls; it must still offer Save As.
  const item = { id, name: "桌面视频.mp4", state: "saved", target: "desktop",
    startedAt: new Date(Date.now() + 5).toISOString(), path: "/Users/test/Cage/Downloads/桌面视频.mp4" };
  saved = [{ id, name: item.name, path: item.path }];
  downloads = [item];
  await page.waitForFunction(() => window.testDownloadMessages.some(text => text.includes("桌面视频.mp4")));
  assert.equal(calls.length, 0, "a desktop export must not open an automatic browser dialog");
  await page.getByRole("button", { name: "浏览器下载", exact: true }).click();
  const dialog = page.getByRole("dialog", { name: "下载文件" });
  await dialog.getByText(item.path, { exact: true }).waitFor();
  await dialog.getByRole("button", { name: "另存为…", exact: true }).click();
  await waitFor(() => calls.some(call => call.action === "saveBrowserDownload"));
  await dialog.getByRole("button", { name: "在文件夹中显示", exact: true }).click();
  await waitFor(() => calls.some((call) => call.action === "browserDownloadAction" && call.id === id));
  await page.reload();
  await page.getByRole("button", { name: "打开浏览器", exact: true }).click();
  await page.getByRole("button", { name: "浏览器下载", exact: true }).click();
  await dialog.getByText(item.path, { exact: true }).waitFor();
  assert.equal(calls.filter((call) => call.action === "saveBrowserDownload").length, 1, "history reopened a save dialog");
  const openError = "文件打开关联未能完成，请在 Cage 下载列表中打开文件。";
  downloads = [{ ...item, openError }];
  await dialog.getByText(openError, { exact: true }).waitFor();
  await page.waitForFunction(error => window.testDownloadMessages.some(message => message.includes(error)), openError);
  assert.equal(await page.getByRole("button", { name: "浏览器下载", exact: true }).getAttribute("title"), "有下载需要处理，点击查看");
  await dialog.getByText(item.path, { exact: true }).waitFor();
  downloads = [item];
  await dialog.getByText(openError, { exact: true }).waitFor({ state: "hidden" });
  saved = [];
  downloads = [{ ...item, state: "failed", retryable: true, path: "", error: "共享目录暂时不可写" }];
  await page.reload();
  await page.getByRole("button", { name: "打开浏览器", exact: true }).click();
  await page.getByRole("button", { name: "浏览器下载", exact: true }).click();
  await dialog.getByText("共享目录暂时不可写", { exact: true }).waitFor();
  assert.ok(!(await page.evaluate(() => window.testDownloadMessages))
    .some(message => message.includes("共享目录暂时不可写")), "reopening historical failures must not interrupt the workbench");
  await dialog.getByRole("button", { name: "重试保存", exact: true }).click();
  await waitFor(() => retries === 1);
  assert.equal(await dialog.getByRole("button", { name: "另存为…", exact: true }).count(), 0);
  await page.keyboard.press("Escape");

  // Save a new desktop export directly, then deliver an older read out of
  // order while the same panel remains open. Returning must not prompt again.
  await page.getByTitle("安装或打开 ChatGPT / Codex Linux 应用").click();
  const trigger = page.getByRole("button", { name: "ChatGPT / Codex 下载", exact: true });
  await trigger.waitFor();
  const staged = { ...item, id: manualID, name: "报告.pdf", path: "/Users/test/Cage/Downloads/报告.pdf",
    startedAt: new Date().toISOString() };
  downloads = [staged];
  await page.getByTitle("新下载已完成，点击打开或另存为", { exact: true }).waitFor();
  assert.equal(calls.filter(call => call.id === manualID).length, 0);
  holdRead = true;
  await trigger.click();
  await waitFor(() => pendingRead);
  await dialog.getByText(staged.path, { exact: true }).waitFor();
  await dialog.getByRole("button", { name: "另存为…", exact: true }).click();
  await dialog.getByText(destination.path, { exact: true }).waitFor();
  await pendingRead.fulfill({ json: [] });
  await pendingRead.request().response().then((response) => response.finished());
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  assert.ok(await dialog.getByText(destination.path, { exact: true }).isVisible());
  await page.keyboard.press("Escape");
  await page.getByRole("button", { name: "返回浏览器", exact: true }).click();
  await page.getByRole("button", { name: "浏览器下载", exact: true }).click();
  await dialog.getByText(destination.path, { exact: true }).waitFor();
  assert.equal(calls.filter(call => call.action === "saveBrowserDownload" && call.id === manualID).length, 1);
  assert.deepEqual(errors, []);
  console.log("PASS: desktop export, cancel, reveal, history, retry, ChatGPT Save As, late saved path and no duplicate prompt");
} finally { await browser.close(); }
