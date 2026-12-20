import assert from "node:assert/strict";
import { DesktopLoginFocus } from "../../internal/cage/browser-login.mjs";
import { createWorkbench } from "./workbench-fixture.mjs";

const retiredRequests = [];
const { browser, page, state, errors } = await createWorkbench({
  clientContext: { mode: "local", desktop_gateway: true, connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "connected" } },
  beforeNavigate: async (page, state) => {
    Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13" });
    state.account.guest_system = "debian-13";
    page.on("request", request => {
      const path = new URL(request.url()).pathname;
      if (path.endsWith("/external-session-restore")) retiredRequests.push(path);
    });
    await page.addInitScript(() => {
      window.__CAGE_TEST_DIAGNOSTIC__ = true;
      window.EventSource = class extends EventTarget {
        constructor() { super(); window.desktopBrowserEvents = this; }
        close() {}
      };
    });
    await page.route("**/api/chatgpt-desktop**", (route) => {
      if (route.request().url().endsWith("/vnc-credentials"))
        return route.fulfill({ json: { password: "fixture-only" } });
      return route.fulfill({ json: { installed: true, running: true, managed: true } });
    });
    await page.route("**/api/firefox", route => route.fulfill({ json: { installed: false, running: false } }));
    await page.route("**/api/codex-accounts*", route => route.fulfill({
      json: { accounts: [], guest_supported: true, detection_status: "ready" },
    }));
  },
});

try {
  assert.equal(await page.title(), "Codex Cage");
  assert.equal(await page.getByRole("button", { name: /Claude/ }).count(), 0);
  const desktop = page.getByRole("region", { name: "ChatGPT / Codex" });
  try {
    await page.getByTitle("安装或打开 ChatGPT / Codex Linux 应用").click();
  } catch (error) {
    console.log("ChatGPT smoke buttons:", await page.locator("button").allTextContents());
    console.log("ChatGPT smoke body:", (await page.locator("body").innerText()).slice(0, 4000));
    console.log("ChatGPT smoke page errors:", errors);
    console.log("ChatGPT smoke React error:", await page.evaluate(() => window.__cageReactError || ""));
    throw error;
  }
  await desktop.waitFor();

  const sendState = (event) => page.evaluate((snapshot) => {
    window.desktopBrowserEvents.onmessage({ data: JSON.stringify(snapshot) });
  }, { tabs: state.tabs, active: state.active, ...event });
  const openLogin = async (id, desktopLink) => {
    state.active = id;
    state.tabs.push(desktopLink
      ? { id, kind: "web", login: true, title: "账号授权", url: "https://auth.openai.com" }
      : { id, kind: "web", title: "Example", url: "https://example.com/" });
    await sendState({ focus: true, desktopLink });
  };

  await openLogin("login-first", true);
  const closeBrowser = page.getByRole("button", { name: "关闭浏览器", exact: true });
  await closeBrowser.click();
  await desktop.waitFor();

  await openLogin("background-tab", false);
  await desktop.waitFor();
  const firefox = page.getByRole("region", { name: "独立 Firefox" });
  await sendState({ desktopFocus: true, desktopApp: "firefox", retryLogin: true });
  await firefox.getByRole("button", { name: "下载并安装 Firefox" }).waitFor();
  await firefox.getByText("登录交接未完成。请确认 Firefox 已打开，再返回 ChatGPT / Codex 重新发起登录。").waitFor();
  await page.getByRole("tab", { name: "ChatGPT / Codex", exact: true }).click();
  await desktop.waitFor();
  await sendState({ desktopFocus: true, desktopApp: "firefox" });
  await firefox.waitFor();
  await desktop.waitFor({ state: "hidden" });
  const retryHint = firefox.getByText("登录交接未完成。", { exact: false });
  await retryHint.waitFor({ state: "hidden" });

  await sendState({ desktopFocus: true, desktopApp: "firefox", retryLogin: true });
  await retryHint.waitFor();

  await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
  await desktop.waitFor();
  await page.getByRole("tab", { name: "Firefox", exact: true }).click();
  await firefox.waitFor();
  await retryHint.waitFor({ state: "hidden" });
  await sendState({ desktopFocus: true, desktopApp: "firefox", retryLogin: true });
  await retryHint.waitFor();
  await page.getByTitle("安装或打开 ChatGPT / Codex Linux 应用").click();
  await desktop.waitFor();
  await page.getByRole("tab", { name: "Firefox", exact: true }).click();
  await firefox.waitFor();
  await retryHint.waitFor({ state: "hidden" });
  await page.getByRole("tab", { name: "ChatGPT / Codex", exact: true }).click();
  await desktop.waitFor();

  // The callback wins even if a previous CLI login publishes a retry late.
  state.tabs.at(-1).title = "设备登录已结束";
  await sendState({ desktopFocus: true, desktopApp: "firefox", deviceLogin: true, retryLogin: true });
  await page.waitForFunction(() => document.title.startsWith("设备登录已结束"));
  assert.ok(await desktop.isVisible(), "an unrelated device login must not replace ChatGPT");

  // The same ordering during a stream outage must still deliver the app
  // callback on reconnect. The CLI gets its own HTTP response.
  const focus = new DesktopLoginFocus();
  await sendState({ desktopFocus: true, desktopApp: "firefox", deviceLogin: false });
  await firefox.waitFor();
  await page.evaluate(() => window.desktopBrowserEvents.onerror());
  focus.announce({ desktop_app: "chatgpt" }, false);
  focus.announce({ desktop_app: "firefox", device_login: true, retry_login: true }, false);
  await page.evaluate(() => window.desktopBrowserEvents.onopen());
  await sendState(focus.take() || {});
  await desktop.waitFor({ timeout: 3000 });
  assert.equal(focus.take(), null);

  // A user may visit account management while the guest is opening Firefox
  // or while the application is processing the callback.
  const accounts = page.getByRole("main", { name: "账号管理", exact: true });
  const openAccounts = async () => {
    await page.getByRole("button", { name: /^账号管理(?:\s*\d+)?$/ }).click();
    await accounts.waitFor();
  };
  await openAccounts();
  await sendState({ desktopFocus: true, desktopApp: "firefox" });
  await accounts.waitFor({ state: "hidden" });
  await firefox.waitFor();
  await openAccounts();
  // A CLI login started before the desktop callback may finish later. Keep
  // its new terminal available, but leave ChatGPT in front.
  const login = Promise.withResolvers();
  await page.route("**/api/terminals", async route => {
    const body = route.request().postDataJSON();
    if (body?.kind !== "codex-login") return route.fallback();
    await login.promise;
    const tab = { ...body, id: "abcdabcdabcdabcd", title: "Codex 账号登录" };
    state.terminals.push(tab);
    return route.fulfill({ json: tab });
  });
  const starting = page.waitForRequest(r => r.url().endsWith("/api/terminals") && r.method() === "POST");
  await accounts.getByRole("button", { name: "登录新账号" }).click();
  await starting;
  await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
  await accounts.waitFor({ state: "hidden" });
  await desktop.waitFor();
  login.resolve();
  await page.getByRole("tab", { name: /Codex 账号登录/ }).waitFor();
  assert.ok(await desktop.isVisible(), "a late CLI login terminal must not replace ChatGPT");

  // A tab can finish opening after the callback. Keep the result available
  // when the browser is reopened, without switching away from ChatGPT.
  const openBrowser = page.getByRole("button", { name: "打开浏览器", exact: true });
  const editor = page.getByRole("button", { name: /^打开 .* 的编辑器$/ });
  const settlePaint = () => page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  const lateTab = async (action, trigger, tab) => {
    const endpoint = "**/api/browser/" + action;
    const release = Promise.withResolvers();
    await page.route(endpoint, async route => {
      await release.promise;
      await route.fulfill({ json: tab });
    }, { times: 1 });
    const started = page.waitForRequest(endpoint);
    await trigger.click();
    await started;
    await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
    await desktop.waitFor();
    state.tabs.push(tab);
    state.active = tab.id;
    // The guest may publish the new tab before the HTTP reply arrives.
    if (action === "editor") await sendState({ focus: true });
    const response = page.waitForResponse(endpoint);
    release.resolve();
    await (await response).finished();
    await settlePaint();
    assert.ok(await desktop.isVisible(), `a late ${action} result must not replace ChatGPT`);
    await openBrowser.click();
    const retained = page.locator(`[data-tab-id="${tab.id}"]`).getByRole("tab");
    await retained.click();
    assert.equal(await retained.getAttribute("aria-selected"), "true");
  };
  await openBrowser.click();
  await lateTab("new", page.getByRole("button", { name: "新建网页", exact: true }),
    { id: "late-page", kind: "web", title: "新标签页", url: state.settings.browser_home_url });
  await page.getByRole("button", { name: "浏览器菜单", exact: true }).click();
  await lateTab("settings", page.getByRole("menuitem", { name: "设置", exact: true }),
    { id: "late-settings", kind: "browser-settings", title: "设置", url: "cage://settings#general" });
  const searchSettings = page.getByRole("textbox", { name: "搜索浏览器设置" });
  const extensionId = "a".repeat(32);
  const optionsUrl = `chrome-extension://${extensionId}/options.html`;
  await page.route("**/api/browser/extensions", route => route.fulfill({ json: {
    items: [{ id: extensionId, name: "示例扩展", enabled: true, optionsUrl }],
  } }), { times: 1 });
  await searchSettings.fill("扩展");
  const options = page.getByRole("button", { name: "扩展选项", exact: true });
  await options.waitFor();
  await lateTab("extensions", options,
    { id: "late-options", kind: "web", title: "扩展选项", url: optionsUrl });
  await page.locator('[data-tab-id="late-settings"]').getByRole("tab").click();
  await searchSettings.fill("扩展");
  await lateTab("internal-page", page.getByRole("button", { name: "Chromium 扩展管理" }),
    { id: "late-internal", kind: "web", title: "浏览器设置", url: "chrome://extensions/" });
  await lateTab("editor", editor,
    { id: "late-editor", kind: "editor", title: "文件编辑器", workspace: state.settings.workspace });
  await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
  await desktop.waitFor();
  await editor.click();
  await desktop.waitFor({ state: "hidden" });
  await page.locator('[data-browser-tab="late-editor"]').waitFor();

  // Delay a close until Firefox or ChatGPT is visible. The response should
  // remove the tab without bringing its neighbour to the foreground.
  const lateClose = async (endpoint, trigger, app, pane, beforeReply) => {
    const release = Promise.withResolvers();
    await page.route(endpoint, route => release.promise.then(() => route.fallback()), { times: 1 });
    const started = page.waitForRequest(endpoint);
    await trigger.click();
    await started;
    await sendState({ desktopFocus: true, desktopApp: app });
    await pane.waitFor();
    await beforeReply?.();
    const response = page.waitForResponse(endpoint);
    release.resolve();
    await (await response).finished();
    await settlePaint();
    assert.ok(await pane.isVisible(), `a late close must not replace ${app}`);
  };
  state.tabs = [
    { id: "closing", kind: "web", title: "待关闭网页", url: "https://example.com/closing" },
    { id: "retained", kind: "web", title: "保留网页", url: "https://example.com/retained" },
    { id: "chosen", kind: "web", title: "手动选择的网页", url: "https://example.com/chosen" },
  ];
  state.active = "closing";
  await sendState({ focus: true });

  // During an event-stream outage a direct tab choice supersedes the old
  // pane hint. Automatically activating a neighbour after a close does not.
  const activation = "**/api/browser/activate";
  await page.route(activation, route => {
    focus.noteActivation(route.request().postDataJSON(), new Set(state.tabs.map(tab => tab.id)));
    return route.fallback();
  }, { times: 2 });
  const reconnectAfter = async (app, trigger) => {
    await page.evaluate(() => window.desktopBrowserEvents.onerror());
    focus.announce({ desktop_app: app }, false);
    const response = page.waitForResponse(activation);
    await trigger.click();
    await (await response).finished();
    await page.evaluate(() => window.desktopBrowserEvents.onopen());
    await sendState(focus.take() || {});
    await settlePaint();
  };
  const chosen = page.getByRole("tab", { name: "手动选择的网页" });
  await reconnectAfter("firefox", chosen);
  assert.ok(await chosen.isVisible(), "a missed Firefox hint must yield to a newer tab selection");
  assert.equal(await chosen.getAttribute("aria-selected"), "true");
  await reconnectAfter("chatgpt", page.getByRole("button", { name: "关闭 手动选择的网页" }));
  await desktop.waitFor();
  state.active = "closing";
  await sendState({ focus: true, desktopLink: true });
  const tabPollEndpoint = "**/api/browser/tabs";
  const finishTabPoll = Promise.withResolvers();
  const closingTab = page.getByRole("tab", { name: "待关闭网页" });
  await lateClose("**/api/browser/close", page.getByRole("button", { name: "关闭 待关闭网页" }), "firefox", firefox, async () => {
    const polled = Promise.withResolvers();
    await page.route(tabPollEndpoint, route => {
      const snapshot = structuredClone({ tabs: state.tabs, active: state.active });
      polled.resolve();
      return finishTabPoll.promise.then(() => route.fulfill({ json: snapshot }));
    }, { times: 1 });
    const request = page.waitForRequest(tabPollEndpoint);
    await page.evaluate(() => window.desktopBrowserEvents.onerror());
    await request;
    await polled.promise;
    await page.evaluate(() => window.desktopBrowserEvents.onopen());
  });
  await openBrowser.click();
  await page.getByRole("tab", { name: "保留网页" }).waitFor();
  await closingTab.waitFor({ state: "detached" });
  const tabPoll = page.waitForResponse(tabPollEndpoint);
  finishTabPoll.resolve();
  await (await tabPoll).finished();
  await settlePaint();
  assert.equal(await closingTab.count(), 0, "an older poll must not restore a closed browser tab");

  // On reconnect the first browser snapshot can carry a missed login hint
  // while the workbench is still fetching the previously focused terminal.
  const terminal = { id: "0123456789abcdef", title: "上次的终端", kind: "shell", workspace: state.settings.workspace };
  const neighbour = { ...terminal, id: "fedcba9876543210", title: "保留的终端" };
  const restored = page.getByRole("tab", { name: terminal.title, exact: true });
  state.terminals = [terminal, neighbour];
  const saveFocus = focus => page.evaluate(value => localStorage.setItem("cage-terminal-focus", JSON.stringify(value)), focus);
  const readFocus = () => page.evaluate(() => JSON.parse(localStorage.getItem("cage-terminal-focus")));
  const reloadWithStream = async () => {
    await page.reload();
    await page.waitForFunction(() => Boolean(window.desktopBrowserEvents?.onmessage));
  };
  await saveFocus({ terminal: terminal.id });
  const list = Promise.withResolvers();
  await page.route("**/api/terminals", route => list.promise.then(() => route.fallback()), { times: 1 });
  // The HTTP snapshot still has a tab removed by the first stream event.
  state.tabs.push({ id: "stale", kind: "web", title: "重连前的网页", url: "https://example.com/stale" });
  const initialTabs = page.waitForResponse("**/api/browser/tabs");
  await reloadWithStream();
  await (await initialTabs).finished();
  await page.evaluate(() => window.desktopBrowserEvents.onopen());
  state.tabs.pop();
  await sendState({ desktopFocus: true, desktopApp: "firefox", deviceLogin: false });
  await firefox.waitFor();
  list.resolve();
  await restored.waitFor();
  assert.ok(await firefox.isVisible(), "a delayed terminal list must not replace the authorization page");
  assert.equal(await readFocus(), null);
  await restored.click();
  await firefox.waitFor({ state: "hidden" });
  assert.equal((await readFocus()).terminal, terminal.id, "the terminal is still selectable");

  // An empty browser snapshot normally restores the previous terminal.
  // If that same snapshot carries a callback, the callback takes priority.
  const lastPage = state.tabs[0];
  await openBrowser.click();
  await closeBrowser.waitFor();
  await page.getByRole("tab", { name: lastPage.title }).waitFor();
  assert.equal(await page.getByRole("tab", { name: "重连前的网页" }).count(), 0,
    "a delayed terminal list must not restore a tab already removed by the stream");
  state.tabs = [];
  state.active = "";
  await sendState({});
  await closeBrowser.waitFor({ state: "hidden" });
  await settlePaint();
  assert.equal(await restored.getAttribute("aria-selected"), "true");
  state.tabs = [lastPage];
  state.active = lastPage.id;
  await sendState({});
  await settlePaint();
  await openBrowser.click();
  await closeBrowser.waitFor();
  state.tabs = [];
  state.active = "";
  await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
  await closeBrowser.waitFor({ state: "hidden" });
  await desktop.waitFor();
  await settlePaint();
  assert.ok(await desktop.isVisible(), "last-tab fallback must not override the callback");

  await restored.click();
  await restored.hover();
  await page.getByRole("group", { name: `${terminal.title} 的操作` }).getByRole("button", { name: "关闭终端" }).click();
  await lateClose(`**/api/terminals/${terminal.id}`, page.getByRole("dialog").getByRole("button", { name: "关闭终端" }), "chatgpt", desktop);
  await restored.waitFor({ state: "detached" });
  await page.getByRole("tab", { name: neighbour.title }).waitFor();
  assert.equal(await readFocus(), null, "closing a terminal must not save its neighbour over the callback");

  // A recovery already in flight must also yield to the app callback.
  const conversation = "01234567-89ab-cdef-0123-456789abcdef";
  await saveFocus({ terminal: terminal.id, conversation });
  state.terminals = [];
  const path = "**/api/cli/sessions/" + conversation + "/open";
  const recovery = Promise.withResolvers();
  await page.route(path, route => recovery.promise.then(() => route.fallback()), { times: 1 });
  const opening = page.waitForRequest(path);
  await reloadWithStream();
  const request = await opening;
  assert.equal(request.postDataJSON().recover_terminal_id, terminal.id);
  const canceled = page.waitForEvent("requestfailed", { predicate: r => r === request, timeout: 5000 });
  await sendState({ desktopFocus: true, desktopApp: "chatgpt" });
  await Promise.all([desktop.waitFor(), canceled]);
  recovery.resolve();
  assert.equal(await readFocus(), null);
  assert.deepEqual(retiredRequests, [], "Codex Cage startup must not call the retired client recovery endpoint");
  assert.deepEqual(errors, []);
  console.log("PASS: ChatGPT authorization selects independent Firefox and its callback returns to the desktop");
} finally {
  await browser.close();
}

const repairs = [];
const brokenDesktop = await createWorkbench({
  beforeNavigate: async (page, state) => {
    Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13" });
    await page.route("**/api/chatgpt-desktop", route => route.fulfill({
      json: { installed: true, repair_required: true, running: false },
    }));
    await page.route("**/api/chatgpt-desktop/*", route => {
      const action = new URL(route.request().url()).pathname.split("/").at(-1);
      repairs.push(action);
      return route.fulfill({ json: { id: "repair-job" } });
    });
  },
});
try {
  const page = brokenDesktop.page;
  await page.getByTitle("安装或打开 ChatGPT / Codex Linux 应用").click();
  await page.getByText("ChatGPT 的启动文件缺失或无法执行，请先修复安装。").waitFor();
  await Promise.all([
    page.waitForResponse("**/api/chatgpt-desktop/install"),
    page.getByRole("button", { name: "修复安装", exact: true }).click(),
  ]);
  assert.deepEqual(repairs, ["install"]);
  assert.deepEqual(brokenDesktop.errors, []);
  console.log("PASS: A missing ChatGPT launcher prompts for repair and does not automatically start");
} finally {
  await brokenDesktop.browser.close();
}

const startReadiness = [];
const reconnectingGuest = await createWorkbench({
  beforeNavigate: async (page, state) => {
    Object.assign(state.status, { ready: false, vm_running: true, guest_system: "debian-13" });
    await page.route("**/api/chatgpt-desktop", route => route.fulfill({
      json: { installed: true, running: false },
    }));
    await page.route("**/api/chatgpt-desktop/start", route => {
      startReadiness.push(state.status.ready);
      if (!state.status.ready) return route.fulfill({ status: 503, body: "guest is reconnecting" });
      return route.fulfill({ json: { id: "start-job" } });
    });
  },
});
try {
  const { page, state, errors } = reconnectingGuest;
  await page.getByTitle("安装或打开 ChatGPT / Codex Linux 应用").click();
  const desktop = page.getByRole("region", { name: "ChatGPT / Codex" });
  const open = desktop.getByRole("button", { name: "打开 ChatGPT / Codex", exact: true });
  await open.waitFor();
  assert.equal(await open.isDisabled(), true, "manual start must wait for the guest connection");
  assert.deepEqual(startReadiness, [], "automatic start must also wait for the guest connection");
  const start = page.waitForResponse("**/api/chatgpt-desktop/start");
  state.status.ready = true;
  await start;
  assert.deepEqual(startReadiness, [true]);
  assert.deepEqual(errors, []);
  console.log("PASS: ChatGPT waits for the guest connection before starting automatically");
} finally {
  await reconnectingGuest.browser.close();
}

// Exercise the terminal-to-browser handoff in the same authorization check.
await import("./agent-login-return-smoke.mjs");
