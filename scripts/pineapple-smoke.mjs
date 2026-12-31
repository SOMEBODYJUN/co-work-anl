// Only the disposable runner starts WebView2 with a local testing endpoint.
// Capture the installed app's pages. Never capture the desktop or a personal session.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { setTimeout as delay } from "node:timers/promises";
import { chromium } from "playwright-core";

assert.equal(process.env.GITHUB_ACTIONS, "true");
assert.equal(process.env.RUNNER_ENVIRONMENT, "github-hosted");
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
  const loopEnd = await pet.waitForFunction(() => {
    const dog = document.querySelector(".pet-sprite");
    return dog?.dataset.state === "walking" && dog.dataset.frame === "7"
      && dog.complete ? dog.currentSrc : false;
  }, undefined, { polling: 10 });
  const loopEndBytes = await pet.evaluate(async url => {
    const response = await fetch(url);
    if (!response.ok) throw new Error("Could not read the installed walking frame");
    return Array.from(new Uint8Array(await response.arrayBuffer()));
  }, await loopEnd.jsonValue());
  assert.match(process.env.PINEAPPLE_WALKING_07_SHA256 ?? "", /^[a-f0-9]{64}$/i);
  assert.equal(createHash("sha256").update(Buffer.from(loopEndBytes)).digest("hex"),
    process.env.PINEAPPLE_WALKING_07_SHA256.toLowerCase());
  console.log("Installed walking/07.png matches the reviewed source frame.");
  await capture("sleeping");
  await surface.click({ delay: 650 });
  await capture("happy");
  await capture("sitting");
  await surface.click();
  await capture("petting");
  await sprite("sitting").waitFor();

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
  await chat.locator('[title="设置"]').click();
  await visible(chat, "settings", true);
  const settings = await appWindow("settings");
  await visible(settings, "settings", true);
  assert.equal(await settings.getByLabel("Base URL").inputValue(), "https://example.invalid/v1");
  assert.equal(await settings.getByLabel("Model").inputValue(), "pineapple-ci");
  await settings.screenshot({ path: "captures/settings.png" });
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
