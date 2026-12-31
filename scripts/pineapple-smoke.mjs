// Only the disposable runner starts WebView2 with a local testing endpoint.
// Capture the installed app's pages. Never capture the desktop or a personal session.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { setTimeout as delay } from "node:timers/promises";
import { chromium } from "playwright-core";

assert.equal(process.env.GITHUB_ACTIONS, "true");
assert.equal(process.env.RUNNER_ENVIRONMENT, "github-hosted");
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const sourceRoot = "integrations/pineapple/src/assets";
const skins = { illustrated: "pet", realistic: "pet-skins/realistic", pixel: "pet-skins/pixel" };
const dist = ".state/desktop/maodie/dist/assets";
const builtPNGs = new Set(readdirSync(dist).filter(file => file.endsWith(".png"))
  .map(file => digest(readFileSync(join(dist, file)))));
for (const folder of Object.values(skins)) {
  const root = join(sourceRoot, folder);
  const frames = readdirSync(root, { recursive: true }).filter(file => file.endsWith(".png"));
  assert.equal(frames.length, 48, folder);
  for (const file of frames) {
    const path = join(root, file);
    assert.ok(builtPNGs.has(digest(readFileSync(path))), "Production build omitted " + path);
  }
}
console.log("Found all 144 reviewed frames in the production frontend.");
// An initially hidden WebView may not navigate until the user opens its window.
const endpoint = "http://127.0.0.1:9222";
function windowLabel(url) {
  const parsed = URL.parse(url);
  if (parsed?.hostname !== "tauri.localhost") return;
  return parsed.searchParams.get("window") || "pet";
}
async function waitForWebView() {
  const deadline = Date.now() + 30000;
  let status;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(endpoint + "/json/list", { signal: AbortSignal.timeout(1500) });
      const targets = await response.json();
      status = targets.map(t => [t.type, windowLabel(t.url) ?? "other"].join("/")).join(", ");
      if (targets.some(t => windowLabel(t.url))) {
        console.log("Initial WebView targets:", status);
        return;
      }
    } catch (error) {
      status = error.cause?.code ?? error.message;
    }
    await delay(300);
  }
  throw new Error("WebView2 did not expose a Tauri page within 30 s. " + status);
}
await waitForWebView();
const browser = await chromium.connectOverCDP(endpoint, { timeout: 15000 });
try {
  async function appWindow(label) {
    const deadline = Date.now() + 18000;
    while (Date.now() < deadline) {
      const pages = browser.contexts().flatMap(context => context.pages());
      const page = pages.find(p => windowLabel(p.url()) === label);
      if (page) {
        page.setDefaultTimeout(18000);
        await page.waitForFunction(label =>
          window.__TAURI_INTERNALS__?.metadata.currentWindow.label === label, label);
        console.log("Connected to", label);
        return page;
      }
      await delay(100);
    }
    throw new Error("WebView missing after opening " + label);
  }
  const pet = await appWindow("pet");
  const surface = pet.locator(".pet-window");
  const sprite = state => pet.locator('.pet-sprite[data-state="' + state + '"]');
  async function capture(skin, state, lastFrame = false) {
    const frame = await pet.waitForFunction(([skin, state, lastFrame]) => {
      const dog = document.querySelector(".pet-sprite");
      if (dog?.dataset.skin !== skin || dog.dataset.state !== state || !dog.complete ||
          dog.naturalWidth !== 512 || dog.currentSrc !== dog.src) return false;
      const index = Number(dog.dataset.frame);
      if (lastFrame ? index !== 7 : (index < 2 || index > 4)) return false;
      return { index, url: dog.currentSrc, rendering: getComputedStyle(dog).imageRendering };
    }, [skin, state, lastFrame], { polling: 10 });
    const { index, url, rendering } = await frame.jsonValue();
    if (!lastFrame || state === "sitting") {
      const name = lastFrame ? "style-" + skin : (skin === "illustrated" ? state : skin + "-" + state);
      await pet.screenshot({ path: "captures/" + name + ".png", omitBackground: true });
    }
    assert.equal(rendering, skin === "pixel" ? "pixelated" : "auto");
    const hash = await pet.evaluate(async url => {
      const response = await fetch(url);
      if (!response.ok) throw new Error("Could not read the installed frame");
      const bytes = await crypto.subtle.digest("SHA-256", await response.arrayBuffer());
      return Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, "0")).join("");
    }, url);
    const source = join(sourceRoot, skins[skin], state, "0" + index + ".png");
    assert.equal(hash, digest(readFileSync(source)), source);
    if (skin === "illustrated" && state === "walking" && index === 7) {
      assert.equal(hash, process.env.PINEAPPLE_WALKING_07_SHA256?.toLowerCase());
    }
    console.log("Installed image matches the reviewed source:", source);
  }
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
  async function exercise(skin) {
    await capture(skin, "walking");
    if (skin === "illustrated") await capture(skin, "walking", true);
    await capture(skin, "sleeping");
    await surface.click({ delay: 650 });
    await capture(skin, "happy");
    await capture(skin, "sitting");
    await surface.click();
    await capture(skin, "petting");
    await sprite("sitting").waitFor();
  }
  await exercise("illustrated");

  await surface.click({ button: "right" });
  await visible(pet, "chat", true);
  const chat = await appWindow("chat");
  await visible(chat, "chat", true);
  await chat.locator(".chat-window textarea").waitFor();
  assert.equal(await chat.locator(".dialog-titlebar strong").innerText(), "菠萝之王");
  await chat.screenshot({ path: "captures/chat.png" });
  // A test endpoint with no saved credential exercises frontend -> Rust -> Windows
  // keyring -> chat error event without sending a model request.
  await chat.locator(".chat-window textarea").fill("菠萝，早安！");
  await chat.locator(".chat-window textarea").press("Enter");
  await chat.locator(".error-banner").waitFor();
  assert.equal(await chat.locator(".error-banner").innerText(), "尚未配置 API Key");
  await chat.getByText("生成失败", { exact: true }).waitFor();
  await chat.getByRole("button", { name: "清空" }).click();
  await chat.locator(".chat-empty").waitFor();
  console.log("Native chat rejected a missing Windows credential and recovered after clearing.");
  await chat.locator(".chat-window textarea").fill("切换形象时保留草稿");
  await chat.locator('[title="设置"]').click();
  await visible(chat, "settings", true);
  const settings = await appWindow("settings");
  await visible(settings, "settings", true);
  assert.equal(await settings.getByLabel("Base URL").inputValue(), "https://example.invalid/v1");
  assert.equal(await settings.getByLabel("Model").inputValue(), "pineapple-ci");
  const style = settings.getByLabel("形象风格");
  assert.deepEqual(await style.locator("option").allTextContents(), ["经典插画", "写实菠萝", "像素菠萝"]);
  assert.equal(await style.inputValue(), "illustrated");
  await settings.screenshot({ path: "captures/settings.png" });
  const prefs = join(process.env.APPDATA, "com.maodie.personal-proxy", "maodie.settings.json");
  async function openPreferences() {
    await surface.click({ button: "right" });
    await visible(pet, "chat", true);
    await chat.locator('[title="设置"]').click();
    await visible(chat, "settings", true);
  }
  async function savePreferences(skin, bark) {
    await settings.locator('input[type="range"][max="1"]').press(bark ? "End" : "Home");
    await style.selectOption(skin);
    await settings.locator(".settings-actions .primary-button").click();
    await settings.getByText("设置已保存").waitFor();
    const { settings: saved } = JSON.parse(readFileSync(prefs, "utf8"));
    assert.equal(saved.appearance.skin, skin);
    assert.equal(saved.chat.providerConfig.baseUrl, "https://example.invalid/v1");
    assert.equal(saved.chat.providerConfig.apiKeyRef, "https://example.invalid/v1");
    assert.equal(saved.chat.providerConfig.model, "pineapple-ci");
    assert.equal(saved.interaction.hissProbability, bark ? 1 : 0);
    assert.equal(await chat.locator(".chat-window textarea").inputValue(), "切换形象时保留草稿");
    // An open chat holds the dog sitting. Verify the same neutral pose on every style change.
    if (!bark || skin === "illustrated") await capture(skin, "sitting", true);
    await settings.locator(".dialog-titlebar button").click();
    await visible(chat, "settings", false);
    await chat.locator('[title="关闭"]').click();
    await visible(pet, "chat", false);
  }
  for (const skin of ["realistic", "illustrated", "pixel"]) {
    // The initial illustrated run above has already covered its five non-bark actions.
    if (skin !== "realistic") await openPreferences();
    await savePreferences(skin, skin === "illustrated");
    if (skin !== "illustrated") {
      await exercise(skin);
      await openPreferences();
      await savePreferences(skin, true);
    }
    await surface.click();
    await capture(skin, "hissing");
    await sprite("sitting").waitFor();
  }
  // Cold-start the pet view without a settings event. The last non-default style must survive.
  await pet.reload();
  await pet.waitForFunction(() => {
    const dog = document.querySelector('.pet-sprite[data-skin="pixel"]');
    return dog?.complete && dog.naturalWidth === 512;
  });
  console.log("Reloaded the pet with the persisted pixel style.");
} finally {
  await browser.close();
}
