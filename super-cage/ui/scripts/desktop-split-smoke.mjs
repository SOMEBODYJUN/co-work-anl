import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

// Exercise the Windows workbench at fractional display scaling. The two
// independent RFB servers model the same paths as Debian: ChatGPT receives
// RandR changes after an HTTP request, Firefox accepts SetDesktopSize.
const chatgpt = "/api/chatgpt-desktop/vnc", firefox = "/api/firefox/vnc";
const viewport = { width: 1440, height: 900 };
const dpr = 1.5;
const sizes = [];
let pending;
let density = 2;
const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  displayControl: true, resizePath: firefox, incremental: true, frameInterval: 120,
  size: { width: 1600, height: 1000 },
  onSetDesktopSize(size, apply) {
    if (pending) pending.promise.then(apply);
    else apply();
  },
  // A centred control of fixed logical size. Changing the guest's width
  // moves it. Scaling the old frame instead would change its visible width.
  frame(_frame, { path, width, height }) {
    const ratio = path === firefox ? 1 : density;
    const w = Math.round(120 * ratio), h = Math.round(24 * ratio);
    const update = Buffer.alloc(36);
    update.writeUInt16BE(2, 2);
    const fill = (offset, x, y, width, height, colour) => {
      for (const [index, value] of [x, y, width, height].entries())
        update.writeUInt16BE(value, offset + index * 2);
      update.writeInt32BE(7, offset + 8); // Tight fill, three RGB bytes.
      update.set([0x80, colour, colour, colour], offset + 12);
    };
    fill(4, 0, 0, width, height, path === firefox ? 224 : 184);
    fill(20, (width - w) >> 1, (height - h) >> 1, w, h, 48);
    return update;
  },
});
const { browser, page, errors } = await createWorkbench({
  url: display.url, mockWebSockets: false, viewport, deviceScaleFactor: dpr,
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13", keyboard: "windows" });
    for (const app of ["firefox", "chatgpt-desktop"]) {
      await page.route("**/api/" + app, route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
      await page.route("**/api/" + app + "/vnc-credentials", route => route.fulfill({
        json: { password: "fixture", display_scale: app === "firefox" ? 1 : 2, dynamic_scale: app !== "firefox" },
      }));
    }
    await page.route("**/api/chatgpt-desktop/resize", async route => {
      const size = route.request().postDataJSON();
      sizes.push(size);
      if (pending) await pending.promise;
      density = size.scale;
      display.resize(size, chatgpt);
      return route.fulfill({ json: { ok: true, scale: size.scale } }).catch(() => {});
    });
  },
});
page.setDefaultTimeout(30000);
const split = page.getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox" });
const divider = page.locator(".desktop-divider");
const gpt = page.locator("#desktop-panel-chatgpt canvas");
const ff = page.locator("#desktop-panel-firefox canvas");

// Wait for replacement pixels. Old ones can survive a DesktopSize update.
async function settled(ids = ["chatgpt", "firefox"]) {
  await page.waitForFunction(ids => ids.every(id => {
    const canvas = document.querySelector("#desktop-panel-" + id + " canvas");
    if (!canvas?.width) return false;
    const pane = canvas.closest(".remote-canvas").getBoundingClientRect();
    const frame = canvas.getBoundingClientRect();
    const ratio = id === "firefox" ? 1 : window.devicePixelRatio;
    const { width, height } = canvas;
    if (Math.abs(width - pane.width * ratio) > 1 || Math.abs(height - pane.height * ratio) > 1 ||
        ["left", "top", "right", "bottom"].some(edge => Math.abs(pane[edge] - frame[edge]) > 1.1)) return false;
    const row = canvas.getContext("2d").getImageData(0, Math.floor(height / 2), width, 1).data;
    const left = row.findIndex((value, index) => index % 4 === 0 && value === 48) / 4;
    const right = row.findLastIndex((value, index) => index % 4 === 0 && value === 48) / 4 + 1;
    return Math.abs((left + right) / 2 / ratio - pane.width / 2) < 1.5 &&
      Math.abs((right - left) * frame.width / width - 120) < 1 &&
      [pane.left + 3, pane.right - 3].every(x => [pane.top + 3, pane.bottom - 3]
        .every(y => document.elementFromPoint(x, y) === canvas));
  }), ids);
}

async function until(predicate, reason) {
  const end = Date.now() + 5000;
  while (!predicate() && Date.now() < end) await page.waitForTimeout(20);
  assert.ok(predicate(), reason);
}

const focusIn = id => page.waitForFunction(id =>
  document.activeElement?.closest(".remote-view")?.closest("#desktop-panel-" + id), id);
async function clickEdge(canvas, path, { underToast = false } = {}) {
  const { x, y, width, height } = await canvas.boundingBox();
  const point = { x: Math.floor(x + width - 12), y: Math.floor(y + height - 18) };
  const ratio = path === firefox ? 1 : dpr;
  const hit = await canvas.evaluate((element, { x, y }) => {
    const target = document.elementFromPoint(x, y);
    const toast = document.querySelector("#split-test-toast")?.getBoundingClientRect();
    return {
      expected: target === element,
      target: [target?.tagName, target?.className, target?.closest(".desktop-app-panel")?.id],
      underToast: toast && x >= toast.left && x < toast.right && y >= toast.top && y < toast.bottom,
    };
  }, point);
  const label = `${path} at (${point.x}, ${point.y}), hit ${JSON.stringify(hit.target)}`;
  if (underToast) assert.ok(hit.underToast, `test point must overlap the notification: ${label}`);
  display.stats.pointers.length = 0;
  await page.mouse.click(point.x, point.y);
  assert.ok(hit.expected, `guest edge must be reachable: ${label}`);
  await until(() => display.stats.pointers.some(event => event.buttons & 1), `guest must receive the edge click: ${label}`);
  const clicks = display.stats.pointers.filter(event => event.buttons & 1);
  assert.equal(clicks.length, 1);
  assert.equal(clicks[0].path, path);
  assert.ok(Math.abs(clicks[0].x - (point.x - x) * ratio) <= 1);
  assert.ok(Math.abs(clicks[0].y - (point.y - y) * ratio) <= 1);
  await focusIn(path === firefox ? "firefox" : "chatgpt");
}

async function dragBy(offset) {
  const handle = await divider.boundingBox();
  const center = handle.x + handle.width / 2;
  const y = Math.floor(handle.y + handle.height / 2);
  const before = await Promise.all([gpt.boundingBox(), ff.boundingBox()]);
  const gptCount = sizes.length, ffCount = display.stats.resizes.length;
  pending = Promise.withResolvers();
  await page.mouse.move(center, y);
  await page.mouse.down();
  await page.mouse.move(center + offset, y, { steps: 8 });
  const preview = await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => {
    const [left, right] = [...document.querySelectorAll(".desktop-app-panel canvas")].map(canvas => {
      const pane = canvas.closest(".remote-canvas").getBoundingClientRect();
      const frame = canvas.getBoundingClientRect();
      return { width: frame.width, height: frame.height, available: pane.width, edge: pane.right };
    });
    const grip = document.querySelector(".desktop-divider");
    const hit = document.elementFromPoint(left.edge + 2, innerHeight / 2);
    resolve({ left, right, clipped: hit === grip });
  }))));
  await page.mouse.up();
  assert.ok(preview.clipped, "the old guest image must not cover the divider");
  for (const [i, panel] of [preview.left, preview.right].entries()) {
    assert.ok(Math.abs(panel.available - before[i].width - (i ? -offset : offset)) < 2, "the two panes must exchange the dragged width");
    assert.ok(Math.abs(panel.width - before[i].width) < 1 && Math.abs(panel.height - before[i].height) < 1,
      `guest text must stay at the same scale while resizing: ${before[i].width}×${before[i].height} became ${panel.width}×${panel.height}`);
  }
  await until(() => sizes.length > gptCount && display.stats.resizes.length > ffCount, "both guest displays must be resized");
  pending.resolve();
  pending = null;
  await settled();
  assert.equal(sizes.at(-1).scale, dpr);
}

try {
  await split.click({ timeout: 60000 });
  await settled();
  await clickEdge(ff, firefox);
  await page.keyboard.down("Shift");
  await dragBy(-128);
  await focusIn("firefox");
  await until(() => display.stats.keysByPath[firefox]?.some(key => !key.down && key.symbol === 0xffe1),
    "moving the divider must release Shift on the original guest");
  await page.keyboard.up("Shift");
  // The first drag puts the bottom-right corner of ChatGPT under the
  // workbench's transient notification. Reproduce that overlap even on
  // slower hosts where the startup notification has already disappeared.
  await page.locator(".app").evaluate(app => {
    const toast = document.createElement("div");
    toast.id = "split-test-toast";
    toast.className = "toast";
    toast.textContent = "声音格式不兼容";
    const button = document.createElement("button");
    button.className = "toast-action";
    button.textContent = "查看提示";
    button.onclick = () => button.remove();
    toast.append(button);
    app.append(toast);
  });
  const action = page.locator("#split-test-toast .toast-action");
  await action.click();
  assert.equal(await action.count(), 0, "a notification's action must still receive its own click");
  await clickEdge(gpt, chatgpt, { underToast: true });
  await page.locator("#split-test-toast").evaluate(toast => toast.remove());
  await dragBy(210);
  await focusIn("chatgpt");
  await clickEdge(ff, firefox);
  const preferred = (await gpt.boundingBox()).width;
  await page.getByRole("button", { name: "单独显示 Firefox" }).click();
  await gpt.waitFor({ state: "hidden" });
  await settled(["firefox"]);
  await focusIn("firefox");
  await split.click();
  await settled();
  await focusIn("firefox");
  await page.getByRole("button", { name: "收起侧栏", exact: true }).click();
  await settled();
  await page.getByRole("button", { name: "展开侧栏", exact: true }).click();
  await settled();
  assert.equal(await page.locator("#desktop-panel-firefox").getAttribute("data-focused"), "true");
  await page.setViewportSize({ width: 650, height: 820 });
  await page.locator('.desktop-divider[aria-orientation="horizontal"]').waitFor();
  await divider.press("ArrowUp");
  await settled();
  await clickEdge(gpt, chatgpt);
  await page.setViewportSize(viewport);
  await page.locator('.desktop-divider[aria-orientation="vertical"]').waitFor();
  await settled();
  assert.ok(Math.abs((await gpt.boundingBox()).width - preferred) < 1, "the horizontal split must survive stacking");
  // Cancelling a real drag must also restore the saved column layout.
  const handle = await divider.boundingBox();
  await page.mouse.move(handle.x + handle.width / 2, handle.y + 120);
  await page.mouse.down();
  await page.mouse.move(handle.x - 70, handle.y + 120, { steps: 4 });
  await page.keyboard.press("Escape");
  await page.mouse.up();
  await settled();
  assert.ok(Math.abs((await gpt.boundingBox()).width - preferred) < 1, "Escape must roll back a drag");
  await divider.press("Home");
  await settled();
  assert.ok(Math.abs((await gpt.boundingBox()).width - 320) < 1, "Home must keep the guest minimum");
  await divider.press("Enter");
  await settled();
  assert.ok(Math.abs((await gpt.boundingBox()).width - (await ff.boundingBox()).width) < 1);
  await divider.press("End");
  await settled();
  await divider.dblclick();
  await settled();
  assert.ok(Math.abs((await gpt.boundingBox()).width - (await ff.boundingBox()).width) < 1);
  assert.equal(display.stats.paths[chatgpt], 1);
  assert.equal(display.stats.paths[firefox], 1);
  assert.deepEqual(errors, []);
  console.log("PASS: dual-desktop pixel scale, reflow, pointer and keyboard routing across live drags and layout changes");
} finally {
  pending?.resolve();
  await browser.close();
  await display.close();
}
