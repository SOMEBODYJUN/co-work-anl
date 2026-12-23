// Exercise the production noVNC keyboard against a loopback RFB display.
// Key-up in a different DOM element doesn't reach the original canvas.
import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", { frameInterval: 150 });
const { browser, page, errors } = await createWorkbench({
  url: display.url, mockWebSockets: false, viewport: { width: 1260, height: 800 },
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    await page.addInitScript(() => {
      Object.defineProperty(navigator, "platform", { value: "Win32" });
      localStorage.setItem("cage-browser-tab-layout", JSON.stringify("vertical"));
    });
    Object.assign(state.status, { ready: true, vm_running: true, keyboard: "windows", projects: [state.settings.workspace] });
    state.tabs = [
      { id: "game", kind: "web", title: "Play", url: "http://localhost:5173" },
      { id: "report", kind: "web", title: "Worksheet", url: "http://localhost:8172" },
    ];
    state.active = "game";
  },
});
page.setDefaultTimeout(10000);
const { keys } = display.stats;
const tab = name => page.getByRole("tab", { name, exact: true }).first();
const canvas = page.locator(".browser-lane .remote-canvas canvas");
const open = page.getByRole("button", { name: "打开浏览器", exact: true }).first();
const waitForKeys = async (down, symbols) => {
  for (let i = 0; i < 100; i++) {
    if (symbols.every(symbol => keys.some(k => k.down === down && k.symbol === symbol))) return;
    await page.waitForTimeout(25);
  }
  assert.fail("Missing " + (down ? "key-down" : "key-up") + " in " + JSON.stringify(keys));
};
try {
  await open.click();
  await page.waitForFunction(() => document.querySelector(".browser-lane .remote-canvas canvas")?.width > 50);
  const focusGame = () => canvas.click({ position: { x: 120, y: 70 } });
  for (const test of ["address", "switch-tab", "deactivate", "home"]) {
    await focusGame();
    keys.length = 0;
    await page.keyboard.down("w");
    await page.keyboard.down("d");
    await waitForKeys(true, [119, 100]);
    if (test === "address") await page.getByRole("textbox", { name: "网页地址或搜索" }).first().click();
    if (test === "switch-tab") await tab("Worksheet").click();
    if (test === "deactivate") await page.evaluate(() => window.dispatchEvent(new Event("cage-window-deactivated")));
    if (test === "home") await page.getByRole("button", { name: "工作台", exact: true }).click();
    // Both releases must reach the guest *before* lifting either physical key.
    await waitForKeys(false, [119, 100]);
    if (test === "switch-tab") await tab("Play").click();
    if (test === "home") await open.click();
    await focusGame();
    const start = keys.length;
    await page.keyboard.down("d"); // Auto-repeat after returning to the remote view.
    await page.keyboard.up("d");
    await page.keyboard.up("w");
    await page.keyboard.press("a");
    await waitForKeys(false, [97]);
    assert.deepEqual(keys.slice(start), [{ down: true, symbol: 97 }, { down: false, symbol: 97 }], test);
  }
  await page.keyboard.press("Control+Shift+Enter");
  await page.getByRole("menuitem", { name: "普通终端", exact: true }).waitFor();
  assert.deepEqual(errors, []);
  console.log("PASS: leaving a preview releases held movement keys, ignores stale repeats and preserves the vertical-tab shortcut");
} finally {
  await browser.close();
  await display.close();
}
