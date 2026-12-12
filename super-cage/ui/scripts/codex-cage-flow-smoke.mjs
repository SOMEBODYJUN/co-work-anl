import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { createWorkbench } from "./workbench-fixture.mjs";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.CAGE_PLAYWRIGHT_MODULE || "playwright");
const url = process.env.CAGE_UI_URL || "http://127.0.0.1:5198";

async function mobileSessions() {
  const browser = await chromium.launch({ executablePath: process.env.CAGE_TEST_BROWSER_PATH });
  try {
    const page = await browser.newPage({ userAgent: "CageMobile/1", viewport: { width: 390, height: 844 } });
    const project = { path: "/projects/example", name: "测试项目" };
    const created = [];
    const errors = [];
    let codex = false;
    let acceptSession = false;
    page.on("pageerror", error => errors.push(error.message));
    await page.addInitScript(() => localStorage.setItem("super-cage-provider", "claude"));
    await page.route("**/api/**", route => {
      const path = new URL(route.request().url()).pathname;
      if (path.endsWith("/projects")) return route.fulfill({ json: { projects: [project], ready: true, codex, codex_only: true } });
      if (path.endsWith("/sessions") && route.request().method() === "POST") {
        const input = route.request().postDataJSON();
        created.push(input);
        if (!acceptSession) return route.fulfill({ status: 409, contentType: "text/plain; charset=utf-8", body: "请先登录 Codex 账号。" });
        return route.fulfill({ json: { id: input.id, workspace: input.workspace, provider: "codex", turns: [] } });
      }
      if (path.endsWith("/sessions")) return route.fulfill({ json: { sessions: [] } });
      return route.fulfill({ json: { ready: true, turns: [] } });
    });
    await page.goto(`${url}/mobile.html`);
    await page.getByText("请先在电脑的 Codex Cage 中安装 Codex CLI。").waitFor();
    assert.equal(await page.getByRole("button", { name: "发送", exact: true }).isDisabled(), true);

    codex = true;
    await page.reload();
    const composer = page.getByPlaceholder("让 Codex 做点什么…");
    await composer.waitFor();
    assert.equal(await page.getByRole("radiogroup", { name: "选择助手" }).count(), 0);
    assert.equal(await page.getByRole("button", { name: /Claude/ }).count(), 0);
    await composer.fill("查看项目说明");
    await page.getByRole("button", { name: "发送", exact: true }).click();
    await page.getByRole("alert").filter({ hasText: "请先登录 Codex 账号。" }).waitFor();
    assert.equal(await composer.inputValue(), "查看项目说明");

    acceptSession = true;
    const newSessionResponse = () => page.waitForResponse(response => response.request().method() === "POST" && response.url().endsWith("/cli/sessions"));
    const createdSession = newSessionResponse();
    await page.getByRole("button", { name: "发送", exact: true }).click();
    assert.equal((await createdSession).status(), 200);

    await page.goto(`${url}/mobile.html`);
    await page.getByRole("button", { name: "展开侧栏" }).click();
    const drawer = page.getByRole("dialog", { name: "工作区侧栏" });
    const newSession = newSessionResponse();
    await drawer.getByRole("button", { name: "在 测试项目 新建会话" }).click();
    assert.equal((await newSession).status(), 200);
    assert.deepEqual(created.map(({ workspace, provider }) => ({ workspace, provider })),
      Array.from({ length: 3 }, () => ({ workspace: project.path, provider: "codex" })));
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}

async function deviceLogin(format) {
  const opened = [];
  const { browser, page, errors } = await createWorkbench({
    url, mockWebSockets: false,
    async beforeNavigate(page, state) {
      Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13" });
      await page.route("**/api/firefox", route => route.fulfill({ json: { installed: true, running: false } }));
      await page.route("**/api/firefox/codex-device", route => {
        opened.push(route.request().postDataJSON());
        // A successful guest open must also work without a browser-focus event.
        return route.fulfill({ json: { opened: true } });
      });
      await page.routeWebSocket("**/api/**", socket => {
        if (!socket.url().includes("/terminals/")) return socket.close();
        const devicePage = "https://auth.openai.com/codex/device";
        const link = format === "printed" ? devicePage : `\x1b]8;;${devicePage}\x07设备授权\x1b]8;;\x07`;
        socket.send(Buffer.from(link + "\r\n"));
      });
    },
  });
  try {
    await page.getByRole("button", { name: "新建终端", exact: true }).first().click();
    await page.getByRole("menuitem", { name: "普通终端", exact: true }).click();
    const row = page.locator(".xterm-rows > div").filter({ hasText: format === "printed" ? "auth.openai.com/codex/device" : "设备授权" }).first();
    await row.waitFor();
    const rect = await row.boundingBox();
    await page.mouse.move(rect.x + 20, rect.y + rect.height / 2);
    await page.waitForFunction(() => !!document.querySelector(".xterm-cursor-pointer"));
    await page.mouse.down();
    await page.mouse.up();
    const firefox = page.getByRole("region", { name: "独立 Firefox" });
    await firefox.waitFor();
    await firefox.getByRole("button", { name: "返回登录终端" }).click();
    await row.waitFor();
    await firefox.waitFor({ state: "hidden" });
    assert.deepEqual(opened, [{}]);
    assert.equal(page.context().pages().length, 1);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}

await mobileSessions();
await deviceLogin("printed");
await deviceLogin("OSC 8");
console.log("PASS: mobile uses Codex and device authorization returns to its original terminal");
