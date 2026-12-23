import assert from "node:assert/strict";
import { fileURLToPath } from "node:url";
import { createServer } from "vite";
import { createWorkbench } from "./workbench-fixture.mjs";

const root = fileURLToPath(new URL("..", import.meta.url));
const vite = process.env.CAGE_UI_URL ? null : await createServer({ root, configFile: `${root}/vite.config.js`, server: { host: "127.0.0.1", port: 0 } });
await vite?.listen();
const url = process.env.CAGE_UI_URL || `http://127.0.0.1:${vite.httpServer.address().port}`;
try {
  for (const [platform, navigatorPlatform, modifier] of [
    ["darwin", "MacIntel", "Meta"],
    ["windows", "Win32", "Control"],
    ["linux", "Linux x86_64", "Control"],
  ]) {
    const fixture = await createWorkbench({
      url,
      clientContext: { mode: "local", connection_id: "local", client_platform: platform, server_platform: platform, connection: { state: "disconnected" } },
    });
    const { browser, page, state, errors } = fixture;
    try {
      await page.addInitScript(value => {
        Object.defineProperty(navigator, "platform", { value });
        // The native window can wake during key dispatch. An earlier capture
        // listener updates React before the workbench sees that same Enter.
        window.addEventListener("keydown", event => {
          if (event.key !== "Enter" || window.cageWindowVisible !== false) return;
          window.testWakeKey = event;
          window.cageWindowVisible = true;
          window.dispatchEvent(new Event("cage-window-visibility"));
        }, true);
      }, navigatorPlatform);
      const projectA = "/projects/alpha";
      const projectB = "/projects/beta";
      Object.assign(state.status, { ready: true, vm_running: true, clients: ["codex"], projects: [projectA, projectB], workspace: projectA });
      state.settings.workspace = projectA;
      await page.reload();
      await page.getByRole("region", { name: "项目 beta" }).waitFor();
      const header = page.locator("header.terminal-chrome");
      const checkHeader = async () => {
        assert.equal(await header.getByRole("button", { name: "打开文件", exact: true }).count(), 0);
        assert.equal(await header.getByRole("button", { name: "新建终端", exact: true }).count(), 0);
      };
      await checkHeader();
      await page.getByRole("button", { name: "打开 alpha 的编辑器" }).click();
      await page.getByRole("tab", { name: "文件 · alpha" }).waitFor();
      assert.equal(state.tabs.find(tab => tab.kind === "editor").workspace, projectA);
      await page.getByRole("button", { name: "在 beta 新建终端" }).click();
      await page.getByRole("menuitem", { name: "普通终端" }).click();
      await page.getByRole("tab", { name: "终端 1" }).waitFor();
      assert.equal(state.terminals[0].workspace, projectB);
      await checkHeader();
      await page.getByRole("button", { name: "收起侧栏" }).click();
      // A fast connection may put the caret back in xterm before keydown.
      // Force that ordering so the shortcut cannot accidentally submit input.
      await page.locator(".terminal-lane:not([hidden]) textarea.xterm-helper-textarea").focus();
      await page.evaluate(() => {
        window.cageWindowVisible = false;
        window.dispatchEvent(new Event("cage-window-visibility"));
      });
      await page.keyboard.press(`${modifier}+Shift+Enter`);
      assert.equal(await page.evaluate(() => window.testWakeKey?.defaultPrevented), true,
        "the workbench must consume Enter even when waking the window re-renders the controls");
      await page.getByRole("menuitem", { name: "普通终端" }).click();
      await page.waitForFunction(() => document.querySelector("header.terminal-chrome .current-title")?.textContent === "终端 2");
      assert.equal(state.terminals[1].workspace, projectB);
      await page.evaluate(() => window.cageNativeAction("newTerminal"));
      await page.getByRole("menuitem", { name: /^Codex (会话|终端)$/ }).waitFor();
      await page.keyboard.press("Escape");
      assert.equal(await page.locator(":focus").getAttribute("title"), projectB);
      if (platform === "windows") {
        const groups = [{ workspace: "C:\\沪\\报价", name: "上海" }, { workspace: "D:\\粤\\报价", name: "广州" }];
        state.status.project_groups = groups.map(g => ({ ...g, folders: [g.workspace] }));
        state.status.projects = groups.map(g => g.workspace);
        state.status.workspace = state.settings.workspace = groups[0].workspace;
        state.tabs = [];
        state.terminals = [];
        await page.reload();
        const expand = page.getByRole("button", { name: "展开侧栏", exact: true }).first();
        await expand.click();
        for (const {name, workspace} of groups) {
          await page.getByRole("button", { name: "打开 " + name + " 的编辑器" }).click();
          await page.getByRole("tab", { name: "文件 · " + name, exact: true }).waitFor();
          assert.equal(state.tabs.at(-1).workspace, workspace);
        }
        await page.getByRole("button", { name: "搜索标签页" }).click();
        const input = page.getByLabel("搜索已打开的标签页");
        const results = page.locator(".all-tabs-results button");
        for (const [query, count] of [["上海", 1], ["广州", 1], ["报价", 2], ["沪", 1]]) {
          await input.fill(query);
          assert.equal(await results.count(), count);
        }
        await results.first().click();
        await page.getByRole("tab", { name: "文件 · 上海", selected: true }).waitFor();
      }
      assert.deepEqual(errors, []);
      console.log(`PASS ${platform}: 项目入口、标题栏和收起侧栏后的快捷键`);
    } finally {
      await browser.close();
    }
  }
} finally {
  await vite?.close();
}
