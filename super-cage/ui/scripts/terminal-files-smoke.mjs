import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const { browser, page, errors } = await createWorkbench({ mockWebSockets: false });
const inputs = [], uploads = [], finished = [];
const waitFor = async predicate => {
  const deadline = Date.now() + 7000;
  while (!predicate() && Date.now() < deadline) await new Promise(resolve => setTimeout(resolve, 20));
  assert.ok(predicate(), JSON.stringify({ inputs, uploads, finished, errors }));
};
const newTerminal = async () => {
  await page.getByRole("button", { name: /新建终端$/ }).first().click();
  await page.getByRole("menuitem", { name: "普通终端", exact: true }).click();
};
const drop = async values => page.locator(".terminal-lane:not([hidden]) .terminal-host").evaluate((element, values) => {
  const data = new DataTransfer();
  for (const value of values) data.items.add(new File([value], "分析.csv", { type: "text/csv" }));
  element.dispatchEvent(new DragEvent("drop", { bubbles: true, cancelable: true, dataTransfer: data }));
}, values);
let release;
page.setDefaultTimeout(6500);
try {
  await page.routeWebSocket("**/api/**", socket => {
    if (!socket.url().includes("/terminals/")) return socket.close();
    const id = new URL(socket.url()).pathname.split("/").at(-2);
    socket.onMessage(message => {
      const value = JSON.parse(message);
      if (value.type !== "input") return;
      inputs.push([id, value.data]);
      if (value.receipt) socket.send(JSON.stringify({ type: "input-accepted", receipt: value.receipt }));
    });
    socket.send(Buffer.from("Ready " + id + "\r\n$ "));
  });
  await page.route("**/api/input/files/**", async route => {
    const request = route.request();
    if (request.method() !== "POST") return route.fallback();
    const url = new URL(request.url());
    if (url.pathname.includes("/terminal/")) {
      const value = request.postData();
      uploads.push([url.pathname.split("/").at(-1), value]);
      if (uploads.length === 1) await new Promise(resolve => { release = resolve; });
      if (uploads.length === 2) return route.fulfill({ status: 503, body: "第二份 CSV 传输中断" });
      return route.fulfill({ json: { path: "/guest/" + value + "/分析.csv" } });
    }
    const { id } = request.postDataJSON();
    if (url.pathname.endsWith("/finish")) finished.push(id);
    return route.fulfill({ json: { id } });
  });
  await page.reload();
  await page.getByRole("button", { name: "启动 Codex Cage 环境", exact: true }).click();
  await newTerminal();
  await page.getByText(/Ready term-1/).first().waitFor();
  await drop(["A", "B"]);
  await waitFor(() => release);
  await drop(["C"]);
  await page.keyboard.press("Enter");
  await newTerminal();
  await page.getByText(/Ready term-2/).first().waitFor();
  release();
  await waitFor(() => finished.length === 1);
  assert.deepEqual(inputs, [], "no delayed paste or Enter in either terminal");
  assert.deepEqual(uploads, [["term-1", "A"], ["term-1", "B"], ["term-1", "C"]]);
  await page.getByRole("tab", { name: "终端 1", exact: true }).first().click();
  const list = page.getByRole("region", { name: "本终端附件" });
  await list.getByText(/1\/2/).waitFor();
  await list.getByRole("button", { name: "继续传递" }).click();
  await waitFor(() => inputs.length === 1);
  await list.getByRole("button", { name: "插入路径" }).click();
  await waitFor(() => inputs.length === 2);
  await list.waitFor({ state: "hidden" });
  assert.deepEqual(inputs, [["term-1", "'/guest/A/分析.csv' '/guest/B/分析.csv' "], ["term-1", "'/guest/C/分析.csv' "]]);
  assert.deepEqual(uploads.map(([, name]) => name), ["A", "B", "C", "B"]);
  assert.deepEqual(errors, []);
  console.log("PASS: two CSV batches survive a pane switch and retry only unconfirmed files in their original terminal");
} catch (error) {
  console.error({ inputs, uploads, finished, errors, screen: await page.locator("body").innerText() });
  throw error;
} finally { await browser.close(); }
