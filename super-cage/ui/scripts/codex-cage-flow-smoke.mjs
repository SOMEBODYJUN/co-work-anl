import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { createWorkbench } from "./workbench-fixture.mjs";
import { requestDeadlineMs } from "../src/session-poll.mjs";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.CAGE_PLAYWRIGHT_MODULE || "playwright");
const url = process.env.CAGE_UI_URL || "http://127.0.0.1:5198";

async function mobileSessions() {
  const browser = await chromium.launch({ executablePath: process.env.CAGE_TEST_BROWSER_PATH });
  try {
    const page = await browser.newPage({ userAgent: "CageMobile/1", viewport: { width: 390, height: 844 } });
    const project = { path: "/projects/example", name: "测试项目" };
    const other = { path: "/projects/other", name: "初始项目" };
    const created = [], uploads = [], messages = [], stops = [];
    const chunk = Promise.withResolvers();
    const errors = [];
    let codex = false;
    let creation = "reject";
    let loseReceipt = "";
    let holdTranscript = false;
    let session, discovered;
    page.on("pageerror", error => errors.push(error.message));
    await page.addInitScript(() => localStorage.setItem("super-cage-provider", "claude"));
    await page.route("**/api/**", async route => {
      const path = new URL(route.request().url()).pathname;
      if (path.endsWith("/projects")) return route.fulfill({ json: { projects: [other, project], ready: true, codex, codex_only: true } });
      if (path.includes("/files/upload/")) {
        const input = route.request().postDataJSON();
        if (path.endsWith("/start")) {
          if (uploads.some(item => item.project === input.project && item.dir === input.dir && item.name === input.name))
            return route.fulfill({ status: 409, contentType: "text/plain; charset=utf-8", body: "附件名称已存在。" });
          return route.fulfill({ json: { id: String(uploads.push(input)) } });
        }
        if (path.endsWith("/chunk") && input.id === "2") await chunk.promise;
        if (path.endsWith("/finish")) {
          const { dir, name } = uploads[input.id - 1];
          return route.fulfill({ json: { path: dir + "/" + name } });
        }
        return route.fulfill({ status: 204 });
      }
      if (path.endsWith("/sessions") && route.request().method() === "POST") {
        const input = route.request().postDataJSON();
        created.push(input);
        if (creation === "reject") return route.fulfill({ status: 409, contentType: "text/plain; charset=utf-8", body: "请先登录 Codex 账号。" });
        if (session?.id !== input.id) session = { id: input.id, workspace: input.workspace, provider: "codex", revision: 1, turns: [] };
        if (creation === "owned") Object.assign(session, { owner: "desktop", can_send: false });
        if (creation === "stall") return;
        if (creation === "lost") {
          discovered = session;
          return route.fulfill({ status: 503 });
        }
        return route.fulfill({ json: session });
      }
      if (path.endsWith("/sessions")) return route.fulfill({ json: { sessions: discovered ? [discovered] : [] } });
      if (session && path.endsWith("/" + session.id)) {
        if (holdTranscript) return;
        return route.fulfill({ json: session });
      }
      if (path.endsWith("/stop")) {
        const { request_id } = route.request().postDataJSON();
        stops.push(request_id);
        if (session.turns.at(-1).id !== request_id || session.turns.at(-1).status !== "running") return route.fulfill({ status: 409 });
        holdTranscript = false;
        session.revision++;
        session.turns.at(-1).status = "stopped";
        return route.fulfill({ json: session });
      }
      if (path.endsWith("/messages")) {
        const input = route.request().postDataJSON();
        messages.push(input);
        if (messages.length === 2) return route.fulfill({ status: 409, contentType: "text/plain; charset=utf-8", body: "本次发送被拒绝。" });
        const lost = loseReceipt;
        loseReceipt = "";
        if (lost === "stall") return;
        if (lost === "invalid") {
          loseReceipt = "reject";
          return route.fulfill({ status: 503 });
        }
        if (lost === "reject") return route.fulfill({ status: 400, contentType: "text/plain; charset=utf-8", body: "消息超过长度限制。" });
        if (lost === "before") return route.fulfill({ status: 503 });
        if (lost === "queued") {
          // The host only acknowledges admission here. Its next independent
          // transcript read can stall even while the guest is running.
          const turn = { id: input.request_id, prompt: input.text, status: "queued" };
          const receipt = { ...session, turns: [...session.turns, turn], acknowledged_request_id: input.request_id };
          session.revision++;
          session.turns.push({ ...turn, status: "running" });
          holdTranscript = true;
          return route.fulfill({ json: receipt });
        }
        session.revision++;
        session.turns.push({ id: input.request_id, prompt: input.text, status: lost === "running" ? "running" : "completed" });
        if (lost === "running") return;
        if (lost === "after") return route.fulfill({ status: 503 });
        return route.fulfill({ json: session });
      }
      return route.fulfill({ json: { ready: true, turns: [] } });
    });
    await page.clock.install();
    // A held list read fails while the host still has the same running job.
    // An old revision gets 204, so the first retry must ask for the rows.
    const listPath = "**/api/mobile/cli/sessions*";
    const revision = "1".repeat(32);
    const reads = [];
    await page.route(listPath, route => {
      const after = new URL(route.request().url()).searchParams.get("after");
      reads.push(after);
      if (reads.length === 2) return route.fulfill({ status: 503, contentType: "text/plain; charset=utf-8", body: "会话列表暂时不可用。" });
      if (after === revision) return route.fulfill({ status: 204 });
      return route.fulfill({ json: { revision, sessions: [
        { id: "existing", provider: "codex", title: "运行中的任务", workspace: project.path, active: true },
      ] } });
    });
    await page.goto(`${url}/mobile.html`);
    await page.getByText("请先在电脑的 Codex Cage 中安装 Codex CLI。").waitFor();
    const send = page.getByRole("button", { name: "发送", exact: true });
    assert.equal(await send.isDisabled(), true);
    const running = page.getByRole("button", { name: "运行中的任务" }).locator('[aria-label="正在运行"]');
    const failed = page.getByRole("alert").filter({ hasText: "会话列表暂时不可用。" });
    await running.waitFor();
    await failed.waitFor({ timeout: 5000 });
    await running.waitFor({ state: "hidden" });
    await page.waitForResponse(response => response.status() === 204 && response.url().includes("/cli/sessions?"), { timeout: 5000 });
    await running.waitFor({ timeout: 2000 });
    await failed.waitFor({ state: "hidden" });
    assert.deepEqual(reads, [null, revision, null, revision]);
    await page.unroute(listPath);

    codex = true;
    await page.reload();
    const composer = page.getByPlaceholder("让 Codex 做点什么…");
    await composer.waitFor();
    assert.equal(await page.getByRole("radiogroup", { name: "选择助手" }).count(), 0);
    assert.equal(await page.getByRole("button", { name: /Claude/ }).count(), 0);
    await composer.fill("查看项目说明");
    const upload = name => page.locator('.composer input[type="file"]').setInputFiles({ name, mimeType: "text/plain", buffer: Buffer.from("test") });
    const done = page.locator(".attachment.done");
    await upload("previous.txt");
    await done.waitFor();
    const sendingChunk = page.waitForRequest(req => req.url().endsWith("/upload/chunk"));
    await upload("pending.txt");
    await sendingChunk;
    const aborted = page.waitForRequest(req => req.url().endsWith("/upload/abort"), { timeout: 5000 });
    await page.getByRole("combobox", { name: "选择项目" }).click();
    await page.getByRole("option", { name: /测试项目/ }).click();
    assert.deepEqual((await aborted).postDataJSON(), { id: "2" });
    chunk.resolve();
    await page.locator(".attachment").waitFor({ state: "hidden" });
    assert.equal(await composer.inputValue(), "查看项目说明");
    await send.click();
    await page.getByRole("alert").filter({ hasText: "请先登录 Codex 账号。" }).waitFor();
    assert.equal(await composer.inputValue(), "查看项目说明");

    // The host creates the session but its reply never arrives. Keep the
    // draft editable and retry the same creation ID before sending once.
    creation = "stall";
    const creating = page.waitForRequest(req => req.method() === "POST" && req.url().endsWith("/cli/sessions"));
    await send.click();
    const attempted = (await creating).postDataJSON();
    assert.equal(await send.isDisabled(), true);
    await page.clock.fastForward(requestDeadlineMs(0) + 100);
    await page.getByRole("alert").filter({ hasText: "超时" }).waitFor({ timeout: 3000 });
    assert.equal(await composer.inputValue(), "查看项目说明");
    assert.equal(await composer.isEditable(), true);
    assert.equal(await send.isEnabled(), true);
    assert.equal(messages.length, 0);

    creation = "accept";
    const newSessionResponse = () => page.waitForResponse(response => response.request().method() === "POST" && response.url().endsWith("/cli/sessions"));
    const createdSession = newSessionResponse();
    await send.click();
    assert.equal((await createdSession).status(), 200);
    assert.deepEqual(created.at(-1), attempted);
    await page.getByRole("article", { name: "你的消息" }).waitFor();
    assert.equal(messages.length, 1);
    assert.equal(messages[0].text, "查看项目说明");

    // Rejected attachment-only messages remain editable and can be sent again without uploading twice.
    // Two files can have the same name, for example from different folders.
    await page.clock.setFixedTime(new Date("2026-01-01T12:00:00Z"));
    await upload("retry.txt");
    await done.waitFor();
    await upload("retry.txt");
    await done.nth(1).waitFor({ timeout: 5000 });
    await send.click();
    await page.getByRole("alert").filter({ hasText: "本次发送被拒绝。" }).waitFor();
    assert.equal(await done.count(), 2);
    assert.equal(await send.isEnabled(), true);
    await send.click();
    await done.first().waitFor({ state: "hidden" });
    assert.equal(messages.length, 3);
    assert.equal(messages[1].text, messages[2].text);
    assert.notEqual(uploads[2].name, uploads[3].name);
    for (const upload of uploads.slice(2))
      assert.ok(messages[2].text.includes("`" + upload.dir + "/" + upload.name + "`"));
    assert.deepEqual(uploads.map(input => input.project), [other.path, other.path, project.path, project.path]);

    // The host reports an uncertain receipt when the SSH link breaks.
    // Read the committed turn first, or resend the exact original request.
    const reply = page.getByPlaceholder("给 Codex 发消息");
    for (const stage of ["after", "before"]) {
      const prompt = stage === "after" ? "已接收，回执丢失" : "发送中断，重试一次";
      const count = messages.length;
      loseReceipt = stage;
      await reply.fill(prompt);
      await send.click();
      await page.getByRole("article", { name: "你的消息" }).filter({ hasText: prompt }).waitFor({ timeout: 8000 });
      await page.waitForFunction(() => !document.querySelector(".composer textarea")?.disabled);
      assert.equal(await reply.inputValue(), "");
      assert.equal(messages.length - count, stage === "after" ? 1 : 2);
      assert.deepEqual(messages.at(-1), messages[count]);
      assert.equal(session.turns.filter(turn => turn.prompt === prompt).length, 1);
    }

    // A poll can confirm the running turn while the original POST is stalled.
    loseReceipt = "running";
    await reply.fill("回执挂起时停止任务");
    await send.click();
    await page.getByRole("article", { name: "你的消息" }).filter({ hasText: "回执挂起时停止任务" }).waitFor();
    await page.getByRole("button", { name: "停止运行", exact: true }).click({ timeout: 2500 });
    await page.getByText("已停止", { exact: true }).first().waitFor();
    assert.deepEqual(stops, [messages.at(-1).request_id]);

    // The enabled Stop control must also work between admission and the
    // next transcript read. The host re-checks the turn before stopping.
    loseReceipt = "queued";
    await reply.fill("消息已送达后立即停止");
    await send.click();
    await page.getByText("消息已送达", { exact: true }).waitFor();
    const queuedID = messages.at(-1).request_id;
    await page.getByRole("button", { name: "停止运行", exact: true }).click();
    await page.locator(".status-label").filter({ hasText: "已停止" }).waitFor({ timeout: 3000 });
    assert.equal(stops.length, 2);
    assert.equal(stops.at(-1), queuedID);

    // If even the poll has no receipt, give up waiting for the stalled POST
    // and recover using the same request ID and text.
    loseReceipt = "stall";
    const stalled = page.waitForRequest("**/messages");
    await reply.fill("发送超时后重试同一条消息");
    await send.click();
    const original = (await stalled).postDataJSON();
    await page.clock.fastForward(requestDeadlineMs(0) + 100);
    await page.getByText(/正在重连并确认消息是否送达/).waitFor({ timeout: 3000 });
    await page.getByRole("article", { name: "你的消息" }).filter({ hasText: original.text }).waitFor();
    assert.deepEqual(messages.at(-1), original);
    assert.equal(session.turns.filter(turn => turn.id === original.request_id).length, 1);

    // A definitive validation answer from the resend unlocks the original draft.
    loseReceipt = "invalid";
    await reply.fill("被明确拒绝后仍能修改这条消息");
    await send.click();
    await page.getByRole("alert").filter({ hasText: "消息超过长度限制。" }).waitFor();
    assert.equal(await reply.inputValue(), "被明确拒绝后仍能修改这条消息");
    await reply.fill("修改后发送");
    await send.click();
    await page.getByRole("article", { name: "你的消息" }).filter({ hasText: "修改后发送" }).waitFor();

    // Opening a lost creation from Recent restores the edited draft without
    // sending it. A subsequent new chat in the same project needs a fresh ID.
    await page.getByRole("button", { name: "新对话", exact: true }).click();
    creation = "lost";
    const beforeRecovery = messages.length;
    await composer.fill("从最近的对话找回会话");
    await upload("recover.txt");
    await done.waitFor();
    await send.click();
    await page.getByRole("alert").filter({ hasText: "创建会话尚未确认" }).waitFor();
    const recovered = created.at(-1).id;
    assert.deepEqual(created.at(-1), { id: recovered, workspace: project.path, provider: "codex" });
    const edited = "找回后先核对附件再发送";
    await composer.fill(edited);
    const removed = uploads.at(-1);
    await page.getByRole("button", { name: "移除 recover.txt" }).click();
    await upload("edited.txt");
    await done.waitFor();
    await page.clock.fastForward(5100);
    const opened = page.waitForRequest("**/cli/sessions/" + recovered);
    await page.getByRole("region", { name: "最近的对话" }).getByRole("button", { name: "新会话" }).click();
    await opened;
    await reply.waitFor();
    const attachment = uploads.at(-1);
    const restored = await reply.inputValue();
    assert.ok(restored.startsWith(edited));
    assert.ok(!restored.includes(removed.name));
    assert.ok(restored.includes("`" + attachment.dir + "/" + attachment.name + "`"));
    assert.equal(await reply.isEditable(), true);
    assert.equal(messages.length, beforeRecovery);
    await reply.fill(restored + "\n已核对");
    await send.click();
    await page.getByRole("article", { name: "你的消息" }).filter({ hasText: "已核对" }).waitFor();
    assert.equal(messages.length, beforeRecovery + 1);
    assert.equal(messages.at(-1).text, restored + "\n已核对");
    creation = "accept";
    await page.getByRole("button", { name: "展开侧栏" }).click();
    const drawer = page.getByRole("dialog", { name: "工作区侧栏" });
    const newSession = newSessionResponse();
    await drawer.getByRole("button", { name: "在 测试项目 新建会话" }).click();
    assert.equal((await newSession).status(), 200);
    assert.notEqual(created.at(-1).id, recovered);
    assert.deepEqual(created.map(({ workspace, provider }) => ({ workspace, provider })),
      Array.from({ length: 5 }, () => ({ workspace: project.path, provider: "codex" })));

    // A first message can be waiting for the desktop to release the thread.
    // Changes made in the meantime require an explicit submit.
    await drawer.waitFor({ state: "hidden" });
    await reply.waitFor();
    creation = "owned";
    for (const edit of ["text", "attachment", "unchanged"]) {
      const before = messages.length;
      const createdBefore = created.length;
      const firstRead = page.waitForResponse(response => {
        const id = created.at(-1)?.id;
        return created.length > createdBefore && id && response.request().method() === "GET"
          && new URL(response.url()).pathname.endsWith("/" + id);
      });
      await page.getByRole("button", { name: "新对话", exact: true }).click();
      await composer.fill("等电脑退出后发送");
      await send.click();
      await reply.waitFor();
      await firstRead;
      assert.ok(await send.isDisabled());
      if (edit === "text") await reply.fill("还在编辑的内容");
      else if (edit === "attachment") {
        await upload("review.txt");
        await done.waitFor();
      }
      Object.assign(session, { owner: "", can_send: true, revision: session.revision + 1 });
      await page.clock.fastForward(4100);
      if (edit !== "unchanged") {
        await send.and(page.locator(":enabled")).waitFor({ timeout: 8000 });
        assert.equal(messages.length, before, "edited drafts need another submit");
        await send.click();
      }
      await page.getByRole("article", { name: "你的消息" }).waitFor({ timeout: 3000 });
      assert.equal(messages.length, before + 1);
      if (edit === "text") assert.equal(messages.at(-1).text, "还在编辑的内容");
      else if (edit === "attachment") assert.ok(messages.at(-1).text.includes(uploads.at(-1).name));
      else assert.equal(messages.at(-1).text, "等电脑退出后发送");
    }
    await mobileTerminalRecovery(page);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}

async function mobileTerminalRecovery(page) {
  const id = "0123456789abcdef";
  const offsets = [], inputs = [];
  const first = Buffer.from("第一段\r\n"), next = Buffer.from("第二段\r\n");
  await page.route("**/api/mobile/terminals", route => route.fulfill({ json: {
    terminals: [{ id, kind: "codex", title: "测试终端" }], kinds: ["codex"],
  } }));
  await page.route("**/api/mobile/terminals/*/output*", route => {
    offsets.push(Number(new URL(route.request().url()).searchParams.get("after")));
    if (offsets.length === 1) return route.fulfill({ json: { data: first.toString("base64"), next: first.length } });
    // The second read hangs. Only its retry sees the new output.
    if (offsets.length === 3) return route.fulfill({ json: { data: next.toString("base64"), next: first.length + next.length } });
  });
  await page.route("**/api/mobile/terminals/*/input", route => {
    inputs.push(route.request().postDataJSON().data);
    if (inputs.length === 2) return route.fulfill({ status: 204 });
  });
  await page.getByRole("button", { name: "新对话", exact: true }).click();
  await page.getByRole("button", { name: "终端", exact: true }).click();
  await page.getByRole("button", { name: /测试终端/ }).click();
  const screen = page.locator(".xterm-rows");
  await screen.getByText("第一段", { exact: false }).first().waitFor();
  const sent = page.waitForRequest("**/api/mobile/terminals/*/input");
  await page.getByRole("button", { name: "Esc", exact: true }).click();
  await sent;
  await page.getByRole("button", { name: "Tab", exact: true }).click();
  const resumed = page.waitForRequest("**/api/mobile/terminals/*/output?after=" + (first.length + next.length), { timeout: 5000 });
  await page.clock.fastForward(requestDeadlineMs(0) + 100);
  await page.getByText(/输入是否送达尚未确认/).waitFor({ timeout: 3000 });
  await page.clock.fastForward(1100);
  await resumed;
  await screen.getByText("第二段", { exact: false }).first().waitFor({ timeout: 3000 });
  assert.deepEqual(offsets, [0, first.length, first.length, first.length + next.length]);
  assert.equal((await screen.textContent()).split("第一段").length, 2);
  assert.deepEqual(inputs, ["\x1b"], "neither replay an uncertain key nor send its queued tail");
  const fresh = page.waitForResponse("**/api/mobile/terminals/*/input", { timeout: 3000 });
  await page.getByRole("button", { name: "Tab", exact: true }).click();
  await fresh;
  assert.deepEqual(inputs, ["\x1b", "\t"]);
  const pending = page.waitForRequest("**/api/mobile/terminals/*/input");
  await page.getByRole("button", { name: "Esc", exact: true }).click();
  await pending;
  await page.getByRole("button", { name: "Tab", exact: true }).click();
  const cancelled = page.waitForEvent("requestfailed", { predicate: req => req.url().endsWith("/input"), timeout: 3000 });
  await page.getByRole("button", { name: "返回终端列表" }).click();
  await cancelled;
  await page.clock.fastForward(requestDeadlineMs(0) + 2000);
  assert.deepEqual(inputs, ["\x1b", "\t", "\x1b"], "leaving drops queued keys");
  assert.equal(offsets.length, 4, "leaving the terminal cancels its pending read");
}

async function deviceLogin(format) {
  const opened = [];
  const firstOpen = Promise.withResolvers();
  const failFirst = format === "OSC 8";
  const oauth = format === "OAuth";
  const authorizationURL = oauth ? "https://auth.openai.com:443/oauth/authorize?state=private-fixture%2B42&redirect_uri=http%3A%2F%2Flocalhost%3A1455%2Fauth%2Fcallback" : "https://auth.openai.com/codex/device";
  const { browser, page, errors } = await createWorkbench({
    url, mockWebSockets: false,
    async beforeNavigate(page, state) {
      Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13" });
      await page.addInitScript(() => {
        window.EventSource = class extends EventTarget {
          constructor() { super(); window.desktopBrowserEvents = this; }
          close() {}
        };
      });
      await page.route("**/api/firefox", route => route.fulfill({ json: { installed: true, running: false } }));
      await page.route("**/api/chatgpt-desktop", route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
      await page.route("**/api/chatgpt-desktop/vnc-credentials", route => route.fulfill({ json: { password: "fixture-only" } }));
      await page.route("**/api/firefox/codex-device", async route => {
        opened.push(route.request().postDataJSON());
        await firstOpen.promise;
        // The stream may be reconnecting during either the failed open or the retry.
        if (failFirst && opened.length === 1) return route.fulfill({ status: 502, contentType: "text/plain; charset=utf-8", body: "客机未能打开 Codex 授权页。" });
        return route.fulfill({ json: { opened: true } });
      });
      await page.routeWebSocket("**/api/**", socket => {
        if (!socket.url().includes("/terminals/")) return socket.close();
        const link = format === "printed" ? authorizationURL : `\x1b]8;;${authorizationURL}\x07设备授权\x1b]8;;\x07`;
        socket.send(Buffer.from(link + "\r\n"));
      });
    },
  });
  try {
    await page.getByRole("button", { name: "新建终端", exact: true }).first().click();
    await page.getByRole("menuitem", { name: "普通终端", exact: true }).click();
    const row = page.locator(".xterm-rows > div").filter({ hasText: format === "printed" ? "auth.openai.com/codex/device" : "设备授权" }).first();
    const openDevice = async () => {
      await row.waitFor();
      const rect = await row.boundingBox();
      // Re-enter the link from a different terminal cell on a retry.
      await page.mouse.move(rect.x + 250, rect.y + rect.height * 1.5);
      await page.mouse.move(rect.x + 20, rect.y + rect.height / 2);
      await page.waitForFunction(() => !!document.querySelector(".xterm-cursor-pointer"));
      await page.mouse.down();
      await page.mouse.up();
    };
    const firefox = page.getByRole("region", { name: "独立 Firefox" });
    const back = page.getByRole("button", { name: "返回登录终端" });
    const retry = firefox.getByText("未能在 Firefox 打开授权页。", { exact: false });
    const paint = () => page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
    const sendDeviceRetry = async () => {
      await page.evaluate(() => {
        window.desktopBrowserEvents.onmessage({ data: JSON.stringify({
          tabs: [], desktopFocus: true, desktopApp: "firefox", deviceLogin: true, retryLogin: true,
        }) });
      });
      await paint();
    };
    // A repeated click while Firefox starts must not open a second tab.
    const requested = page.waitForRequest("**/api/firefox/codex-device");
    await openDevice();
    await requested;
    await openDevice();
    // Another terminal's retry carries no request ID. Wait for this one's result.
    await sendDeviceRetry();
    assert.ok(await row.isVisible(), "a broadcast cannot complete a pending device login");
    firstOpen.resolve();
    if (failFirst) {
      await retry.waitFor({ timeout: 5000 });
      await back.click();
      await openDevice();
    }
    await firefox.waitFor();
    await retry.waitFor({ state: "hidden" });
    if (oauth) {
      await page.getByRole("tab", { name: "ChatGPT / Codex", exact: true }).click();
      await page.getByRole("tab", { name: "Firefox", exact: true }).click();
    }
    await back.click();
    await row.waitFor();
    await firefox.waitFor({ state: "hidden" });
    assert.deepEqual(opened, failFirst ? [{}, {}] : oauth ? [{ url: authorizationURL }] : [{}]);

    // Account management keeps the terminal selected in the background.
    // Neither a delayed reply nor the guest's broadcast may reopen Firefox.
    const delayed = Promise.withResolvers();
    const device = "**/api/firefox/codex-device";
    await page.route(device, async route => {
      await delayed.promise;
      return route.fulfill(failFirst ? { status: 502, body: "retry" } : { json: { opened: true } });
    }, { times: 1 });
    const opening = page.waitForRequest(device);
    await openDevice();
    await opening;
    await page.getByRole("button", { name: /^账号管理/ }).click();
    const accounts = page.getByRole("main", { name: "账号管理", exact: true });
    await accounts.waitFor();
    const reply = page.waitForResponse(device);
    delayed.resolve();
    await (await reply).finished();
    await paint();
    assert.ok(await accounts.isVisible(), "a late device-login reply must preserve account management");
    await sendDeviceRetry();
    assert.ok(await accounts.isVisible(), "a late device-login event must preserve account management");
    await page.getByRole("button", { name: "独立 Firefox", exact: true }).click();
    await page.getByRole("tab", { name: "Firefox", exact: true, selected: true }).waitFor();
    assert.equal(await back.count(), 0, "a manual visit must not offer an unrelated login terminal");
    assert.ok(!await retry.isVisible(), "manual Firefox opens do not inherit stale failures");
    assert.equal(page.context().pages().length, 1);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}

await mobileSessions();
await deviceLogin("printed");
await deviceLogin("OSC 8");
await deviceLogin("OAuth");
console.log("PASS: mobile uses Codex, and Firefox device and OAuth login return to the original terminal");

// Keep the Windows installer workflow's existing integration entry point.
await import("./windows-workday-smoke.mjs");
