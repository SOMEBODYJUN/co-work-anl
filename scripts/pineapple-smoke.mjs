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
const manifest = JSON.parse(readFileSync(join(sourceRoot, "pet-motion/manifest.json"), "utf8"));
const dist = ".state/desktop/maodie/dist/assets";
const builtPNGs = new Set(readdirSync(dist).filter(file => file.endsWith(".png"))
  .map(file => digest(readFileSync(join(dist, file)))));
const declared = new Set(Object.values(manifest.skins).flatMap(clips =>
  Object.values(clips).flatMap(clip => clip.frames.map(frame => frame.file))));
for (const file of declared) {
  const path = join(sourceRoot, file);
  assert.ok(builtPNGs.has(digest(readFileSync(path))), "Production build omitted " + path);
}
console.log("Found all", declared.size, "declared motion frames in the production frontend.");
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
  pet.setDefaultTimeout(45000);
  await pet.evaluate(() => {
    window.pineappleObservedClips = {};
    const observe = () => {
      const dog = document.querySelector(".pet-sprite");
      if (!dog?.dataset.skin || !dog.dataset.clip) return;
      const key = dog.dataset.skin;
      const clips = window.pineappleObservedClips[key] ??= [];
      if (!clips.includes(dog.dataset.clip)) clips.push(dog.dataset.clip);
    };
    new MutationObserver(observe).observe(document.body, {
      attributes: true, childList: true, subtree: true, attributeFilter: ["data-clip", "data-frame"],
    });
    observe();
  });
  const surface = pet.locator(".pet-window");
  const sprite = state => pet.locator('.pet-sprite[data-state="' + state + '"]');
  async function capture(skin, state, lastFrame = false, requiredDirection) {
    const frame = await pet.waitForFunction(([skin, state, lastFrame, requiredDirection]) => {
      const dog = document.querySelector(".pet-sprite");
      if (dog?.dataset.skin !== skin || dog.dataset.state !== state || !dog.complete ||
          dog.naturalWidth !== 512 || dog.currentSrc !== dog.src ||
          (requiredDirection && dog.dataset.direction !== requiredDirection)) return false;
      const index = Number(dog.dataset.frame);
      if (lastFrame ? index !== 7 : (index < 2 || index > 4)) return false;
      return { index, clip: dog.dataset.clip, direction: dog.dataset.direction,
        url: dog.currentSrc, rendering: getComputedStyle(dog).imageRendering,
        transform: getComputedStyle(dog).transform };
    }, [skin, state, lastFrame, requiredDirection], { polling: 10 });
    const { index, clip, direction, url, rendering, transform } = await frame.jsonValue();
    if (!lastFrame || state === "sitting") {
      const name = lastFrame ? "style-" + skin : skin + "-" + state + (state === "walking" ? "-" + direction : "");
      await pet.screenshot({ path: "captures/" + name + ".png", omitBackground: true });
    }
    assert.equal(rendering, skin === "pixel" ? "pixelated" : "auto");
    assert.ok(!/^matrix\(-/.test(transform), "Installed pet mirrored the whole asymmetric dog");
    const hash = await pet.evaluate(async url => {
      const response = await fetch(url);
      if (!response.ok) throw new Error("Could not read the installed frame");
      const bytes = await crypto.subtle.digest("SHA-256", await response.arrayBuffer());
      return Array.from(new Uint8Array(bytes), byte => byte.toString(16).padStart(2, "0")).join("");
    }, url);
    const source = join(sourceRoot, manifest.skins[skin][clip].frames[index].file);
    assert.equal(hash, digest(readFileSync(source)), source);
    if (skin === "illustrated" && clip === "walking" && index === 7) {
      assert.equal(hash, process.env.PINEAPPLE_WALKING_07_SHA256?.toLowerCase());
    }
    console.log("Installed image matches the reviewed source:", source);
    return direction;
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
    let direction = await capture(skin, "walking");
    // Move the real native window to its current screen edge, then allow the
    // controller to collect the support phase and actually turn the dog twice.
    for (let turn = 0; turn < 2; turn++) {
      await pet.evaluate(async direction => {
        const invoke = (name, args) => window.__TAURI_INTERNALS__.invoke("plugin:window|" + name, args);
        const [monitor, size, position] = await Promise.all([
          invoke("current_monitor"), invoke("outer_size", { label: "pet" }),
          invoke("outer_position", { label: "pet" }),
        ]);
        if (!monitor) throw new Error("The disposable Windows session has no current monitor");
        const area = monitor.workArea;
        const x = direction === "right" ? area.position.x + area.size.width - size.width : area.position.x;
        const first = document.querySelector(".pet-sprite")?.dataset.frame;
        const until = performance.now() + 2000;
        while (document.querySelector(".pet-sprite")?.dataset.frame === first && performance.now() < until) {
          await new Promise(resolve => setTimeout(resolve, 10));
        }
        // The player exposes the new drawing at the central substep. Let its
        // 18ms tail settle before this one-off physical test relocation.
        await new Promise(resolve => setTimeout(resolve, 45));
        for (let attempt = 0; attempt < 2; attempt++) {
          const dog = document.querySelector(".pet-sprite");
          if (dog?.dataset.state !== "walking" || dog.dataset.direction !== direction) break;
          await invoke("set_position", { label: "pet", value: { Physical: { x, y: position.y } } });
          await new Promise(resolve => setTimeout(resolve, 45));
        }
      }, direction);
      direction = direction === "right" ? "left" : "right";
      await capture(skin, "walking", false, direction);
    }
    await capture(skin, "sleeping");
    await surface.click({ delay: 650 });
    await capture(skin, "happy");
    await capture(skin, "sitting");
    await surface.click();
    await capture(skin, "petting");
    await sprite("sitting").waitFor();
    // Also see a fresh neutral-to-walk path after the interaction.
    await capture(skin, "walking");
    const observed = await pet.evaluate(skin => window.pineappleObservedClips[skin], skin);
    for (const clip of ["sitStand", "standSit", "standRight", "rightStand", "standLeft", "leftStand", "sitSleep", "sleepSit"]) {
      assert.ok(observed.includes(clip), skin + " never played " + clip + " in the installed application: " + observed.join(","));
    }
    console.log("Installed", skin, "played all eight directed transitions and both walking sides.");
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
  const provider = settings.locator("#chat-provider");
  assert.deepEqual(await provider.locator("option").evaluateAll(options => options.map(option => option.value)),
    ["openai-compatible", "taiji-web"]);
  assert.equal(await settings.locator("#chat-max-tokens").getAttribute("max"), "65536");
  assert.equal(await settings.locator("#chat-timeout").getAttribute("max"), "3600");
  assert.equal(await settings.locator("#chat-timeout").inputValue(), "600");
  await provider.selectOption("taiji-web");
  assert.equal(await settings.locator('input[type="password"]').count(), 0);
  assert.equal(await settings.locator("#chat-base-url").count(), 0);
  assert.equal(await settings.locator("#chat-model").inputValue(), "gpt-6.3-astra");
  await settings.locator("#chat-model").fill("gpt-6.3-astra-medium");
  await settings.locator(".settings-actions .primary-button").click();
  await settings.getByText("设置已保存").waitFor();
  let savedProvider = JSON.parse(readFileSync(prefs, "utf8")).settings.chat.providerConfig;
  assert.equal(savedProvider.provider, "taiji-web");
  assert.equal(savedProvider.baseUrl, "https://ai.yj28.online");
  assert.ok(!("apiKeyRef" in savedProvider));
  await settings.screenshot({ path: "captures/taiji-settings.png" });
  // Switching and saving do not invoke authentication or a live site request.
  await provider.selectOption("openai-compatible");
  assert.equal(await settings.locator("#chat-base-url").inputValue(), "https://example.invalid/v1");
  assert.equal(await settings.locator("#chat-model").inputValue(), "pineapple-ci");
  await settings.locator("#chat-max-tokens").fill("65536");
  await settings.locator("#chat-timeout").fill("3600");
  await settings.locator(".settings-actions .primary-button").click();
  await settings.getByText("设置已保存").waitFor();
  savedProvider = JSON.parse(readFileSync(prefs, "utf8")).settings.chat.providerConfig;
  assert.equal(savedProvider.maxOutputTokens, 65536);
  assert.equal(savedProvider.timeoutMs, 3600000);
  assert.equal(savedProvider.apiKeyRef, "https://example.invalid/v1");
  assert.equal(await chat.locator(".chat-window textarea").inputValue(), "切换形象时保留草稿");
  const validation = await settings.evaluate(async () => {
    const verify = async (baseUrl, extra = {}) => {
      const config = { provider: "openai-compatible", baseUrl, apiKeyRef: baseUrl,
        model: "ci-no-request", temperature: 0.8, maxOutputTokens: 65536, timeoutMs: 3600000, ...extra };
      try {
        await window.__TAURI_INTERNALS__.invoke("validate_llm_config", { config, requestId: crypto.randomUUID() });
        return "unexpected_success";
      } catch (error) { return error.code; }
    };
    return {
      loopback: await verify("http://127.0.0.1:9/v1"),
      localhost: await verify("http://localhost:9/v1"),
      remote: await verify("http://127.0.0.1.example.invalid/v1"),
      tokens: await verify("https://example.invalid/v1", { maxOutputTokens: 65537 }),
      timeout: await verify("https://example.invalid/v1", { timeoutMs: 3600001 }),
    };
  });
  // Empty, synthetic credential references stop valid configurations before a
  // request is sent; invalid fields fail even earlier in the release binary.
  assert.deepEqual(validation, { loopback: "api_key_missing", localhost: "api_key_missing",
    remote: "insecure_base_url", tokens: "invalid_output", timeout: "invalid_timeout" });
  console.log("Release settings preserved independent providers and accepted the new loopback/limit values.");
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
