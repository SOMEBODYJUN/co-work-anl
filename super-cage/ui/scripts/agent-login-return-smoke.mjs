// An account-login terminal belongs to no project. Opening its authorization
// page must leave a way back: the sidebar's 账号登录 group and the page's
// 回到登录终端 button both return to the terminal to paste the copied code.
import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const url = "https://accounts.google.com/o/oauth2/v2/auth?client_id=fixture&state=" + "fixture".repeat(12);
const login = {
  id: "login-1", kind: "agent-login", workspace: "", title: "Antigravity 账号登录",
  agent_id: "antigravity", agent_name: "Antigravity", oauth_domains: ["accounts.google.com"], closed: false,
};
const screenshot = process.env.SCREENSHOT || "";
const { browser, page, state, errors } = await createWorkbench({ mockWebSockets: false });
try {
  state.status.ready = state.status.vm_running = true;
  state.terminals = [login];
  await page.addInitScript(() => {
    window.EventSource = class extends EventTarget {
      constructor() { super(); window.browserEvents = this; }
      close() {}
    };
  });
  await page.routeWebSocket("**/api/**", (socket) => {
    if (!socket.url().includes("/terminals/")) return socket.close();
    socket.send(Buffer.from("Open this link to sign in:\r\n" + url + "\r\nEnter the authorization code: "));
  });
  await page.reload();
  const group = page.getByRole("region", { name: "账号登录终端" });
  const terminal = group.getByRole("tab", { name: /Antigravity/ });
  await terminal.click();
  const row = page.locator(".xterm-rows > div").filter({ hasText: "accounts.google.com" }).first();
  const loginPage = page.getByRole("tab", { name: /账号授权/ });
  const openBrowser = page.getByRole("button", { name: "打开浏览器", exact: true });
  const paint = () => page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  const requestLogin = async (id) => {
    const endpoint = "**/api/terminals/*/login-link";
    const reply = Promise.withResolvers();
    await page.route(endpoint, (route) => reply.promise.then(() => route.fulfill({ json: { id } })), { times: 1 });
    const request = page.waitForRequest(endpoint);
    await row.waitFor();
    const rect = await row.boundingBox();
    await page.mouse.move(rect.x + 250, rect.y + rect.height * 1.5);
    await page.mouse.move(rect.x + 20, rect.y + rect.height / 2);
    await page.waitForFunction(() => !!document.querySelector(".xterm-cursor-pointer"));
    await page.mouse.down();
    await page.mouse.up();
    assert.deepEqual((await request).postDataJSON(), { url });
    return async () => {
      const response = page.waitForResponse(endpoint);
      reply.resolve();
      await (await response).finished();
      await paint();
    };
  };
  const snapshot = async (id, focus) => {
    state.active = id;
    state.tabs = [{ id, kind: "web", login: true, incognito: true, title: "账号授权", url: new URL(url).origin }];
    await page.evaluate((snapshot) => {
      window.browserEvents.onopen();
      window.browserEvents.onmessage({ data: JSON.stringify(snapshot) });
    }, { tabs: state.tabs, active: state.active, focus });
    await paint();
  };
  // The guest broadcasts activation before navigation finishes and the
  // login-link request returns the tab ID. Delay the reply until we see it.
  const openLogin = async (id) => {
    const complete = await requestLogin(id);
    await snapshot(id, true);
    await loginPage.waitFor();
    return complete;
  };

  const complete = await openLogin("login-tab");
  await complete();
  await group.waitFor();
  const back = page.getByRole("button", { name: "回到登录终端", exact: true });
  await back.waitFor({ timeout: 3000 });
  if (screenshot) await page.screenshot({ path: screenshot + "-page.png" });
  await back.click();
  await page.locator(".xterm-rows > div").filter({ hasText: "Enter the authorization code" }).first().waitFor();
  await page.waitForFunction(() => !document.querySelector(".browser-login-return"));
  if (screenshot) await page.screenshot({ path: screenshot + "-terminal.png" });

  // Going back through the sidebar while navigation is in flight must not
  // let the late response switch back to the authorization page.
  const late = await openLogin("second-tab");
  await terminal.click();
  await row.waitFor();
  await late();
  assert.ok(await row.isVisible(), "the late reply must respect the terminal selection");
  await openBrowser.click();
  await back.click();
  await row.waitFor();

  // A reconnect can reverse the order. A user who left for Home should
  // still have the return button after opening the new tab manually.
  await page.evaluate(() => window.browserEvents.onerror());
  const early = await requestLogin("background-tab");
  await page.getByRole("button", { name: "工作台", exact: true }).click();
  await row.waitFor({ state: "hidden" });
  await early();
  assert.ok(!await loginPage.isVisible(), "a background reply must leave Home visible");
  await snapshot("background-tab", false);
  await openBrowser.click();
  await page.locator('[data-tab-id="background-tab"]').getByRole("tab").waitFor();
  await back.click();
  await row.waitFor();

  // Closing the last authorization tab also restores the original terminal.
  // Its late reply must not recreate a tab that the user already closed.
  const closed = await openLogin("closed-tab");
  await page.getByRole("button", { name: "关闭 无痕 · 账号授权", exact: true }).click();
  await row.waitFor();
  await closed();
  assert.ok(await row.isVisible(), "the late reply must not reopen a closed tab");
  assert.equal(page.context().pages().length, 1);
  assert.deepEqual(errors, []);
} finally { await browser.close(); }
console.log("The authorization page and the sidebar both lead back to the account-login terminal.");
