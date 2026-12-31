// Only the disposable runner starts WebView2 with a local testing endpoint.
// Capture the installed app's pages. Never capture the desktop or a personal session.
import assert from "node:assert/strict";
import { setTimeout as delay } from "node:timers/promises";
import { chromium } from "playwright-core";

assert.equal(process.env.GITHUB_ACTIONS, "true");
assert.equal(process.env.RUNNER_ENVIRONMENT, "github-hosted");
// connectOverCDP fails immediately on ECONNREFUSED. Wait for all three actual
// pages, including the two hidden windows, before Playwright attaches.
const endpoint = "http://127.0.0.1:9222";
async function waitForWebViews() {
  const deadline = Date.now() + 30000;
  let status;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(endpoint + "/json/list", { signal: AbortSignal.timeout(1500) });
      const targets = await response.json();
      const app = targets.filter(t => t.type === "page" && /^https?:\/\/tauri\.localhost\//.test(t.url));
      if (app.length >= 3) return;
      status = `Found ${app.length} Tauri windows`;
    } catch (error) {
      status = error.cause?.code ?? error.message;
    }
    await delay(300);
  }
  throw new Error("WebView2 did not expose all three app pages within 30 s. " + status);
}
await waitForWebViews();
const browser = await chromium.connectOverCDP(endpoint, { timeout: 15000 });
try {
  const windows = {};
  for (const page of browser.contexts().flatMap(context => context.pages())) {
    const url = new URL(page.url());
    if (url.hostname !== "tauri.localhost") continue;
    windows[url.searchParams.get("window") || "pet"] = page;
    page.setDefaultTimeout(18000);
  }
  const { pet, chat, settings } = windows;
  assert.ok(pet && chat && settings, "All three Tauri windows must be loaded");
  const surface = pet.locator(".pet-window");
  const sprite = state => pet.locator('.pet-sprite[data-state="' + state + '"]');
  const capture = async state => {
    await pet.waitForFunction(expected => {
      const dog = document.querySelector(".pet-sprite");
      return dog?.dataset.state === expected && dog.complete && dog.naturalWidth === 512
        && Number(dog.dataset.frame) >= 2 && Number(dog.dataset.frame) <= 4;
    }, state, { polling: 25 });
    await pet.screenshot({ path: "captures/" + state + ".png", omitBackground: true });
    console.log("Captured", state);
  };
  const visible = (page, label, expected) => page.waitForFunction(
    async ([label, expected]) =>
      await window.__TAURI_INTERNALS__.invoke("plugin:window|is_visible", { label }) === expected,
    [label, expected], { polling: 100 },
  );
  await visible(pet, "pet", true);
  const decorated = await pet.evaluate(() =>
    window.__TAURI_INTERNALS__.invoke("plugin:window|is_decorated", { label: "pet" }));
  assert.equal(decorated, false);
  assert.equal(await surface.evaluate(node => getComputedStyle(node).backgroundColor), "rgba(0, 0, 0, 0)");

  // The fixture shortens idle delays and alternates the two non-sitting states.
  await capture("walking");
  await capture("sleeping");
  await surface.click({ delay: 650 });
  await capture("happy");
  await capture("sitting");
  await surface.click();
  await capture("petting");
  await sprite("sitting").waitFor();

  await surface.click({ button: "right" });
  await visible(chat, "chat", true);
  await chat.locator(".chat-window textarea").waitFor();
  assert.equal(await chat.locator(".dialog-titlebar strong").innerText(), "菠萝之王");
  await chat.screenshot({ path: "captures/chat.png" });
  await chat.locator('[title="设置"]').click();
  await visible(settings, "settings", true);
  await settings.locator('input[type="range"][max="1"]').press("End");
  await settings.locator(".settings-actions .primary-button").click();
  await settings.getByText("设置已保存").waitFor();
  await settings.locator(".dialog-titlebar button").click();
  await chat.locator('[title="关闭"]').click();
  await visible(chat, "chat", false);
  await surface.click();
  await capture("hissing");
  await sprite("sitting").waitFor();
} finally {
  await browser.close();
}
