import assert from "node:assert/strict";
import { mkdir } from "node:fs/promises";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

// Exercise the production React/noVNC path over real sockets. The guest,
// project folders and processes are isolated fixtures, without live accounts.
const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  displayControl: true, sharedClipboard: true, resizePath: "/api/chatgpt-desktop/vnc", incremental: true,
});
const game = "D:\\项目\\游戏", analysis = "D:\\项目\\分析";
const shell = { id: "1234567890abcdef", title: "游戏编译", workspace: game, kind: "shell" };
const reportShell = { id: "fedcba0987654321", title: "数据汇总", workspace: analysis, kind: "shell" };
const until = async (predicate, message) => {
  for (let n = 0; n < 300; n++) {
    if (await predicate()) return;
    await new Promise(resolve => setTimeout(resolve, 20));
  }
  assert.fail(message);
};
const paint = page => page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
const refresh = async page => {
  const response = page.waitForResponse(reply => new URL(reply.url()).pathname === "/api/status");
  for (const visible of [false, true]) await page.evaluate(value => {
    window.cageWindowVisible = value;
    window.dispatchEvent(new Event("cage-window-visibility"));
  }, visible);
  await (await response).finished();
  await paint(page);
};
const home = page => page.locator(".developer-home");
const primary = page => home(page).locator(".developer-home-continue");
const toolbar = page => page.getByRole("banner", { name: "项目工作区" });
const project = page => toolbar(page).getByRole("combobox", { name: "当前 Cage 项目" });
const homeProject = page => home(page).locator(".developer-home-path").getAttribute("title");
const chooseHomeProject = (page, path) => home(page).locator(".developer-home-project-row").filter({ has: page.getByText(path, { exact: true }) }).click();
const returnHome = page => page.getByRole("navigation", { name: "主导航" }).getByRole("button", { name: "工作台", exact: true }).click();
const dock = page => page.locator(".developer-terminal-header");
const canvas = page => page.locator("#desktop-panel-chatgpt canvas");

async function scenario({ running = true, terminals = [shell, reportShell], held = false, heldCreate = false, startMode = "ready", savedSplit = false, proxyConfigured = true, hasProject = true } = {}, work) {
  const release = Promise.withResolvers();
  const activity = { reads: 0, completed: 0, starts: 0, posts: [] };
  const fixture = await createWorkbench({
    url: display.url, mockWebSockets: false, waitForReady: false,
    viewport: { width: 1440, height: 900 },
    clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
    async beforeNavigate(page, state) {
      state.settings.workspace = hasProject ? game : "";
      state.appearance.mode = "light";
      // This fixture supplies display/terminal sockets, not an audio device.
      await page.addInitScript(() => localStorage.setItem("cage.audio", JSON.stringify({ muted: true, volume: 1 })));
      if (savedSplit) await page.addInitScript(() => localStorage.setItem("cage-desktop-split", "true"));
      state.terminals = structuredClone(terminals);
      Object.assign(state.status, { vm_running: running, ready: running, local_vm_storage: true,
        guest_system: "debian-13", projects: hasProject ? [game, analysis] : [] });
      if (!proxyConfigured) await page.route("**/api/proxy", route => route.fulfill({ json: { active: false, selected: "", sources: [] } }));
      await page.route("**/api/environment/guest-systems", route => route.fulfill({ json: { fresh: false, codex_only: true } }));
      await page.route("**/api/start", async route => {
        activity.starts++;
        // Preserve the configured project. The generic fixture deliberately
        // uses a default workspace and would mask selection regressions here.
        Object.assign(state.status, { vm_running: true, ready: startMode === "ready",
          job: { id: "continue-start", kind: "start", running: startMode === "deferred",
            message: startMode === "deferred" ? "正在连接项目环境…" : "项目环境已就绪" } });
        await route.fulfill({ json: { id: "continue-start" } });
      });
      await page.route("**/api/terminals", async route => {
        const request = route.request();
        if (request.method() === "GET") {
          activity.reads++;
          if (held) await release.promise;
          await route.fulfill({ json: state.terminals });
          activity.completed++;
          return;
        }
        assert.equal(request.method(), "POST");
        const body = request.postDataJSON();
        activity.posts.push(body);
        if (heldCreate) await release.promise;
        const terminal = { id: (0xabc000 + activity.posts.length).toString(16).padStart(16, "0"),
          title: "项目 shell", workspace: body.workspace, kind: body.kind };
        state.terminals.push(terminal);
        await route.fulfill({ json: terminal });
      });
      for (const app of ["firefox", "chatgpt-desktop"]) {
        await page.route("**/api/" + app, route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
        await page.route("**/api/" + app + "/vnc-credentials", route => route.fulfill({ json: { password: "fixture", display_scale: 1 } }));
      }
      await page.route("**/api/chatgpt-desktop/resize", async route => {
        const size = route.request().postDataJSON();
        display.resize(size, "/api/chatgpt-desktop/vnc");
        await route.fulfill({ json: { ok: true, scale: size.scale } });
      });
    },
  });
  fixture.page.setDefaultTimeout(12000);
  try {
    await home(fixture.page).waitFor();
    if (hasProject) await until(() => primary(fixture.page).isEnabled(), "the selected installed project must offer Continue");
    await work({ ...fixture, activity, release: () => release.resolve() });
    assert.deepEqual(fixture.errors, []);
  } catch (error) {
    console.error("Project continuation failure", JSON.stringify({ activity, errors: fixture.errors,
      text: await fixture.page.locator(".workbench-main").innerText().catch(() => "page closed") }));
    throw error;
  } finally {
    release.resolve();
    await fixture.browser.close();
  }
}

async function rapidContinue(page) {
  // Same event turn catches duplicate intent before React can disable the
  // button; a serialized Playwright click would miss that boundary.
  await primary(page).evaluate(button => { button.click(); button.click(); });
}

async function reviewHome(page, state) {
  const output = resolve(process.env.CAGE_PROJECT_HOME_CAPTURE || fileURLToPath(new URL("../_output/project-continue", import.meta.url)));
  await mkdir(output, { recursive: true });
  await page.mouse.move(0, 0);
  for (const mode of ["light", "dark"]) {
    if (mode === "dark") {
      state.appearance.mode = mode;
      await page.reload();
      await home(page).waitFor();
      await home(page).getByRole("button", { name: "返回终端「游戏编译」", exact: true }).waitFor();
    }
    await page.waitForFunction(value => document.documentElement.dataset.theme === value, mode);
    await page.evaluate(() => document.fonts.ready);
    for (const [width, height] of [[1440, 900], [1000, 760]]) {
      await page.setViewportSize({ width, height });
      await paint(page);
      // Let real transient feedback expire; the capture must not hide it by
      // changing DOM/styles or confuse fixture clipboard feedback with layout.
      await page.locator(".toast").waitFor({ state: "hidden" });
      const png = await page.screenshot({ path: resolve(output, `project-home-${mode}-${width}.png`), animations: "disabled", scale: "css" });
      // CI logs survive independently of private runner files. Bounded chunks
      // allow review of the actual built UI at both sizes and in both themes.
      if (process.env.CAGE_REVIEW_HOME_LOG !== "0") {
        const label = `REVIEW_HOME_${mode === "dark" ? "DARK_" : ""}${width}`;
        console.log(`${label}_BEGIN`);
        const encoded = png.toString("base64");
        for (let offset = 0; offset < encoded.length; offset += 8192) console.log(encoded.slice(offset, offset + 8192));
        console.log(`${label}_END`);
      }
    }
  }
  state.appearance.mode = "light";
  await page.reload();
  await home(page).waitFor();
  await page.waitForFunction(() => document.documentElement.dataset.theme === "light");
  await page.setViewportSize({ width: 1440, height: 900 });
}

try {
  await scenario({ held: true, savedSplit: true }, async ({ page, state, activity, release }) => {
    await until(() => activity.reads > 0, "ready must precede the held initial terminal list");
    await rapidContinue(page);
    await until(() => activity.reads >= 2, "Continue must ask for authoritative terminals");
    assert.deepEqual(activity.posts, [], "an unread terminal list must not be treated as an empty project");
    assert.equal(await dock(page).isVisible(), false);
    release();
    await dock(page).waitFor();
    await canvas(page).waitFor();
    assert.equal(await page.locator('.desktop-workspace[data-split="false"]').count(), 1,
      "project continuation must not inherit a separate two-app research layout");
    assert.equal(await page.locator("#desktop-panel-firefox").isVisible(), false);
    assert.equal(await dock(page).getByRole("combobox").inputValue(), "terminal:" + shell.id);
    assert.deepEqual(activity.posts, [], "two immediate Continue events must reuse the existing project shell");
    assert.equal(activity.starts, 0);

    const back = toolbar(page).getByRole("button", { name: "返回工作台", exact: true });
    await back.hover();
    const hint = page.getByRole("tooltip").filter({ hasText: "返回工作台" });
    await hint.waitFor();
    await back.click();
    await home(page).waitFor();
    await hint.waitFor({ state: "hidden" });
    await home(page).getByRole("button", { name: "返回终端「游戏编译」", exact: true }).waitFor();
    assert.equal(await toolbar(page).count(), 0, "Home must have a single set of project tools");
    const connections = page.getByText("连接与设备", { exact: true });
    const tailscale = page.getByRole("button", { name: "打开 Tailscale", exact: true });
    assert.equal(await tailscale.isVisible(), false, "connection maintenance must yield space to daily projects");
    await connections.click();
    await tailscale.waitFor();
    await connections.click();
    await reviewHome(page, state);
    await chooseHomeProject(page, analysis);
    await page.waitForFunction(path => JSON.parse(localStorage.getItem("cage-project")) === path, analysis);
    await page.reload();
    await home(page).waitFor();
    assert.equal(await homeProject(page), analysis, "reload must retain the selected authorized project");
    await page.evaluate(() => localStorage.setItem("cage-project", JSON.stringify("Z:\\removed-project")));
    await page.reload();
    await home(page).waitFor();
    assert.equal(await homeProject(page), game, "a removed remembered project must fall back to the actual configured project");
    assert.deepEqual(activity.posts, []);
  });

  await scenario({ running: false }, async ({ page, activity }) => {
    await rapidContinue(page);
    await dock(page).waitFor();
    await canvas(page).waitFor();
    assert.equal(activity.starts, 1, "Continue must start the existing guest exactly once");
    assert.equal(await project(page).inputValue(), game);
    assert.equal(await dock(page).getByRole("combobox").inputValue(), "terminal:" + shell.id);
    assert.deepEqual(activity.posts, [], "starting an existing guest must reconnect its shell");
  });

  await scenario({ running: false, hasProject: false, terminals: [] }, async ({ page, activity }) => {
    const open = home(page).getByRole("button", { name: "打开项目", exact: true });
    assert.equal(await open.count(), 0, "an empty stopped workbench must offer a usable environment start first");
    await home(page).getByRole("button", { name: "启动 Codex Cage 环境", exact: true }).click();
    await open.click();
    await page.getByRole("dialog", { name: "创建项目", exact: true }).waitFor();
    assert.equal(activity.starts, 1);
    assert.deepEqual(activity.posts, []);
  });

  for (const leave of ["project", "settings", "home", "dialog"]) {
    await scenario({ held: true }, async ({ page, activity, release }) => {
      await until(() => activity.reads > 0, "initial list request did not arrive");
      await rapidContinue(page);
      await until(() => activity.reads >= 2, "Continue list request did not arrive");
      if (leave === "project") await chooseHomeProject(page, analysis);
      else if (leave === "settings") {
        await page.locator(".workspace-sidebar").getByRole("button", { name: "设置", exact: true }).click();
        await page.getByRole("region", { name: "设置", exact: true }).waitFor();
      } else if (leave === "dialog") {
        await home(page).getByRole("button", { name: "打开其他项目文件夹", exact: true }).click();
        await page.getByRole("dialog", { name: "打开项目", exact: true }).waitFor();
      } else {
        await returnHome(page);
        assert.equal(await primary(page).isEnabled(), true, "Home must cancel pending entry immediately, before a slow list returns");
      }
      const waiting = activity.reads;
      release();
      await until(() => activity.completed >= waiting, "held terminal replies did not complete");
      await paint(page);
      assert.equal(await dock(page).isVisible(), false, `late Continue must not open a dock after leaving for ${leave}`);
      assert.equal(await canvas(page).isVisible(), false, `late Continue must not open ChatGPT after leaving for ${leave}`);
      assert.deepEqual(activity.posts, []);
      if (leave === "dialog") {
        const chooser = page.getByRole("dialog", { name: "打开项目", exact: true });
        assert.equal(await chooser.isVisible(), true, "a late list must leave the project chooser in place");
        await chooser.getByRole("button", { name: "取消", exact: true }).click();
        await home(page).waitFor();
        assert.equal(await dock(page).isVisible(), false, "canceling the chooser must return to Home without the old project's dock");
        assert.equal(await canvas(page).isVisible(), false, "canceling the chooser must not reveal an unintended desktop");
        assert.equal(await primary(page).isEnabled(), true);
      }
      if (leave === "settings") assert.equal(await page.getByRole("region", { name: "设置", exact: true }).isVisible(), true);
      else {
        assert.equal(await home(page).isVisible(), true);
        assert.equal(await homeProject(page), leave === "project" ? analysis : game);
      }
    });
  }

  for (const outcome of ["failure", "stop"]) {
    await scenario({ running: false, startMode: "deferred" }, async ({ page, state, activity }) => {
      await rapidContinue(page);
      await until(() => activity.starts === 1, "Continue must submit the existing guest start");
      await refresh(page);
      await home(page).getByText("正在连接项目环境…", { exact: true }).waitFor();
      assert.equal(await primary(page).isDisabled(), true);
      if (outcome === "failure") {
        // A live VM does not prove its browser/controller startup succeeded.
        Object.assign(state.status, { vm_running: true, ready: false,
          job: { id: "continue-start", kind: "start", running: false,
            message: "项目环境恢复失败", error: "测试：图形控制通道未能恢复" } });
      } else {
        // A different client or the lifecycle controls can supersede start.
        Object.assign(state.status, { vm_running: false, ready: false,
          job: { id: "external-stop", kind: "stop", running: false, message: "环境已停止" } });
      }
      await refresh(page);
      await until(() => primary(page).isEnabled(), `a completed ${outcome} must release project entry`);
      assert.equal(await primary(page).innerText(), "继续工作");
      assert.equal(await home(page).isVisible(), true);
      assert.equal(await dock(page).isVisible(), false);
      assert.equal(await canvas(page).isVisible(), false);
      assert.deepEqual(activity.posts, []);
      assert.equal(activity.starts, 1, "an interrupted entry must not restart itself");
      if (outcome === "failure") {
        assert.equal(state.status.vm_running, true);
        await home(page).getByText("测试：图形控制通道未能恢复", { exact: true }).waitFor();
      }
    });
  }

  const codexTask = { ...shell, id: "1234567890abcdee", kind: "codex", title: "Codex 任务" };
  const priorTask = { ...codexTask, id: "1234567890abcdec", title: "先前的 Codex 任务" };
  const auth = { ...codexTask, id: "1234567890abcdeb", kind: "codex-login", title: "Codex 登录" };
  await scenario({ proxyConfigured: false, terminals: [shell, priorTask, codexTask, auth, reportShell] }, async ({ page, activity, state }) => {
    await rapidContinue(page);
    await dock(page).waitFor();
    assert.equal(await dock(page).getByRole("combobox").inputValue(), "terminal:" + codexTask.id,
      "Continue must attach the project's active Codex task even when the running environment has no selected proxy");
    assert.deepEqual(activity.posts, []);
    assert.equal(activity.starts, 0);

    await dock(page).getByRole("combobox").selectOption("terminal:" + priorTask.id);
    await dock(page).getByRole("combobox").selectOption("terminal:" + auth.id);
    const preference = await page.evaluate(path => JSON.parse(localStorage.getItem("cage-project-docks"))[path], game);
    assert.equal(preference.id, "terminal:" + priorTask.id, "a temporary login terminal must not replace the saved task");
    await page.reload();
    await primary(page).click();
    await dock(page).waitFor();
    assert.equal(await dock(page).getByRole("combobox").inputValue(), "terminal:" + priorTask.id,
      "continuing after reload must select the last working terminal and leave login state alone");
    assert.deepEqual(activity.posts, []);

    // Desktop startup is a guest job, but does not affect an existing PTY.
    state.status.job = { id: "app-start", kind: "chatgpt-desktop-start", running: true, message: "正在打开应用…" };
    await refresh(page);
    await toolbar(page).getByRole("button", { name: "返回工作台", exact: true }).click();
    await home(page).getByText("正在打开应用…", { exact: true }).waitFor();
    await home(page).getByRole("button", { name: "返回终端「Codex 任务」", exact: true }).click();
    await page.locator(".terminal-lane:not([hidden]) .current-title").filter({ hasText: codexTask.title }).waitFor();
    assert.deepEqual(activity.posts, []);
    assert.equal(state.status.job.running, true);
  });

  await scenario({ heldCreate: true, terminals: [
    { ...shell, kind: "codex-login", title: "正在登录 Codex" },
    { ...shell, id: "234567890abcdef1", closed: true, title: "已结束编译" },
    reportShell,
  ] }, async ({ page, activity, state, release }) => {
    await rapidContinue(page);
    await until(() => activity.posts.length === 1, "a new project must request its shell first");
    await paint(page);
    assert.equal(await page.locator(".desktop-workspace").count(), 0,
      "the app must wait for terminal admission instead of competing for the environment operation lock");
    release();
    await dock(page).waitFor();
    await canvas(page).waitFor();
    await until(() => activity.posts.length === 1 && state.terminals.length === 4, "a project without a live shell must create one");
    assert.deepEqual(activity.posts, [{ workspace: game, kind: "shell" }]);
    assert.equal(await dock(page).getByRole("combobox").inputValue(), "terminal:" + state.terminals.at(-1).id,
      "Continue must not reuse a login terminal, closed shell, or another project's shell");
  });
  await scenario({ heldCreate: true, terminals: [reportShell] }, async ({ page, state, activity, release }) => {
    await rapidContinue(page);
    await until(() => activity.posts.length === 1, "new shell creation did not begin");
    await chooseHomeProject(page, analysis);
    const acknowledged = page.waitForResponse(reply => reply.request().method() === "POST" && new URL(reply.url()).pathname === "/api/terminals");
    release();
    await (await acknowledged).finished();
    await paint(page);
    assert.equal(await homeProject(page), analysis);
    assert.equal(await page.locator(".desktop-workspace").count(), 0, "a late shell acknowledgement must not open an old project");
    assert.equal(state.terminals.at(-1).workspace, game, "the accepted shell remains in its original project without stealing focus");
  });
  console.log("PASS: project continuation, empty-project boot, live Codex reuse, offline terminal access during app startup, navigation cancellation, and ordered application startup");
} finally {
  await display.close();
}
