import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

// Manual research detours keep the last terminal on disk, but must never
// bring it in front while the user is still working in a desktop pane.
// The separate chatgpt-login smoke covers intentional authorization handoff.
const a = { id: "1234567890abcdef", title: "游戏编译", workspace: "C:\\dev\\islands", kind: "shell" };
const b = { id: "fedcba0987654321", title: "数据汇总", workspace: "D:\\reports\\orders", kind: "shell" };
const launches = [];
const { page, browser, errors, state } = await createWorkbench({
  mockWebSockets: false,
  clientContext: {
    mode: "local", desktop_gateway: true, connection_id: "test-research",
    client_platform: "windows", server_platform: "windows", connection: { state: "connected" },
  },
  beforeNavigate: async (page, state) => {
    Object.assign(state.status, {
      ready: true, vm_running: true, guest_system: "debian-13", projects: [a.workspace, b.workspace],
    });
    state.settings.workspace = a.workspace;
    state.terminals = [a, b];
    page.on("request", request => {
      const path = new URL(request.url()).pathname;
      if (request.method() === "POST" && /^\/api\/(terminals$|cli\/sessions(?:$|\/.*\/open$|\/new$))/.test(path))
        launches.push(path);
    });
    for (const app of ["firefox", "chatgpt-desktop"]) {
      await page.route("**/api/" + app, route => route.fulfill({ json: { installed: true, managed: true, running: true } }));
      await page.route("**/api/" + app + "/vnc-credentials", route => route.fulfill({ json: { password: "fixture" } }));
    }
    await page.routeWebSocket("**/api/**", socket => {
      if (!socket.url().includes("/terminals/")) return socket.close();
      const id = new URL(socket.url()).pathname.split("/").at(-2);
      socket.send(Buffer.from(id === b.id ? "REPORT-B-42\r\n" : "GAME-A-12\r\n"));
    });
  },
});
const tab = terminal => page.getByRole("tab", { name: terminal.title, exact: true });
const output = page.locator(".terminal-lane:not([hidden]) .xterm-rows");
const focus = () => page.evaluate(() => JSON.parse(localStorage.getItem("cage-terminal-focus")));
const checkB = async () => {
  await output.getByText("REPORT-B-42").waitFor();
  assert.equal(await tab(b).getAttribute("aria-selected"), "true");
  assert.equal((await focus())?.terminal, b.id);
};
try {
  await tab(a).click();
  await output.getByText("GAME-A-12").waitFor();
  await tab(b).click();
  await checkB();
  for (const [desktop, returnFirst] of [[null], ["独立 Firefox"], ["ChatGPT / Codex"], ["独立 Firefox", true]]) {
    if (desktop) {
      await page.locator(".workspace-sidebar").getByRole("button", { name: desktop, exact: true }).click();
      const pane = page.getByRole("region", { name: desktop, exact: true });
      await pane.waitFor();
      // Waking the window forces a fresh list. Wait for its changed title
      // to reach the sidebar before checking which surface won focus.
      state.terminals[0] = { ...state.terminals[0], title: state.terminals[0].title + "!" };
      for (const visible of [false, true]) {
        await page.evaluate(visible => {
          window.cageWindowVisible = visible;
          window.dispatchEvent(new Event("cage-window-visibility"));
        }, visible);
      }
      await tab(state.terminals[0]).waitFor();
      assert.ok(await pane.isVisible(), desktop + " must stay in front after a terminal list update");
      assert.equal((await focus())?.terminal, b.id, desktop + " must preserve the previous terminal");
      if (returnFirst) {
        await tab(b).click();
        await checkB();
      }
    }
    await page.reload();
    await checkB();
    assert.deepEqual(launches, []);
    assert.equal(state.terminals.length, 2);
  }
  assert.deepEqual(errors, []);
  console.log("PASS: manual Firefox and ChatGPT visits retain terminal B on reload without stealing focus or starting another process.");
} finally {
  await browser.close();
}
