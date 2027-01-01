// Normal UI inputs in the installed release, using only disposable synthetic saves.
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { setTimeout as delay } from "node:timers/promises";
import { chromium } from "playwright-core";
import neighborhood from "./neighborhood-smoke.cjs";

assert.equal(process.env.GITHUB_ACTIONS, "true");
assert.equal(process.env.RUNNER_ENVIRONMENT, "github-hosted");
const file = join(process.env.APPDATA, "com.maodie.personal-proxy", "world.json");
const installedExe = join(process.env.LOCALAPPDATA, "菠萝之王", "maodie-desktop-pet.exe");
const report = { windows: [], resources: {}, frameIntervals: null };
const powershell = code => execFileSync("pwsh", ["-NoProfile", "-NonInteractive", "-Command",
  "[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false); $OutputEncoding = [Console]::OutputEncoding; " + code],
  { encoding: "utf8", timeout: 20000, windowsHide: true }).trim();
const processInfo = () => JSON.parse(powershell(`
$app = @(Get-Process -Name maodie-desktop-pet -ErrorAction Stop)
if ($app.Count -ne 1) { throw 'Expected exactly one app' }
$all = @(Get-CimInstance Win32_Process -Filter "Name='maodie-desktop-pet.exe' OR Name='msedgewebview2.exe'")
$ids = [Collections.Generic.HashSet[int]]::new(); [void]$ids.Add($app[0].Id)
do { $count = $ids.Count; foreach ($p in $all) { if ($ids.Contains($p.ParentProcessId)) { [void]$ids.Add($p.ProcessId) } } } while ($count -ne $ids.Count)
$group = @(Get-Process -Id @($ids) -ErrorAction SilentlyContinue)
@{pid=$app[0].Id;exe=$app[0].Path;processes=$group.Count;workingBytes=($group | Measure-Object WorkingSet64 -Sum).Sum;privateBytes=($group | Measure-Object PrivateMemorySize64 -Sum).Sum} | ConvertTo-Json -Compress
`));
const browser = await chromium.connectOverCDP("http://127.0.0.1:9222", { timeout: 30000 });
const allPages = () => browser.contexts().flatMap(c => c.pages());
const route = page => {
  const url = URL.parse(page.url());
  return url?.hostname === "tauri.localhost" ? url.searchParams.get("window") || "pet" : null;
};
async function pageFor(kind) {
  const until = Date.now() + 35000;
  while (Date.now() < until) {
    const page = allPages().find(p => route(p) === kind);
    if (page) { page.setDefaultTimeout(30000); return page; }
    await delay(100);
  }
  throw new Error("Missing native WebView " + kind);
}
const pet = await pageFor("pet");
const visible = expected => pet.waitForFunction(async expected =>
  await window.__TAURI_INTERNALS__.invoke("plugin:window|is_visible", { label: "pet" }) === expected,
expected, { polling: 100, timeout: 30000 });
const seed = (scene = "home", owner = { x: 683, y: 710 }, dog = { x: 891, y: 737 }, extra = {}) => {
  assert.equal(allPages().filter(p => route(p) === "world").length, 0, "Close world before seeding a fixture");
  writeFileSync(file, JSON.stringify({ schemaVersion: 1, scene, owner, dog, windowOpen: false,
    needs: { pee: .95, poop: .75, water: .25, rest: .12 }, deposits: [], muted: true, volume: .35, ...extra }));
};
async function open(classic = true) {
  await pet.locator(".pet-window").click({ button: "right" });
  const chat = await pageFor("chat");
  await pet.waitForFunction(async () =>
    await window.__TAURI_INTERNALS__.invoke("plugin:window|is_visible", { label: "chat" }),
  undefined, { polling: 100 });
  await chat.locator(".world-entry").click();
  const world = await pageFor("world");
  const cdp = await world.context().newCDPSession(world);
  await cdp.send("Emulation.setFocusEmulationEnabled", { enabled: false });
  await world.locator('main.world[data-ready="true"][data-paused="false"]').waitFor({ timeout: 45000 });
  await visible(false);
  assert.equal(await world.locator("canvas").count(), 1);
  assert.match(await world.locator("main.world").getAttribute("data-scene"), /^(W001|W002|W004|W005|S6-001)$/);
  const label = await world.evaluate(() => window.__TAURI_INTERNALS__.metadata.currentWindow.label);
  assert.match(label, /^world-\d+$/);
  assert.ok(!report.windows.includes(label), "A retired native window was reused");
  report.windows.push(label);
  if (classic) {
    await world.getByRole("button", { name: "暂停", exact: true }).click();
    await world.getByRole("button", { name: "回访经典小世界", exact: true }).click();
    await world.locator('main.world[data-ready="true"][data-paused="false"]:is([data-scene="home"],[data-scene="park"])')
      .waitFor({ timeout: 45000 });
    assert.ok(await world.locator("canvas").evaluate(c => c.width > 1000 && c.height > 600));
  }
  await world.locator(".world-screen").focus();
  return world;
}
async function capture(world, name, picture) {
  const path = "captures/world-" + name + ".png";
  if (picture) writeFileSync(path, Buffer.from(picture.split(",")[1], "base64"));
  else await world.screenshot({ path });
}
async function close(world, native = false) {
  if (native) {
    powershell(`
Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public static class WorldClose { [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(IntPtr c,string n); [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr w,uint m,IntPtr a,IntPtr b); }'
$window = [WorldClose]::FindWindow([IntPtr]::Zero, '菠萝之王 · 小屋与散步')
if ($window -eq [IntPtr]::Zero -or -not [WorldClose]::PostMessage($window,0x10,[IntPtr]::Zero,[IntPtr]::Zero)) { throw 'Could not click native X' }
`);
  } else {
    await world.getByRole("button", { name: "暂停", exact: true }).click();
    await world.getByRole("button", { name: "保存并回桌面", exact: true }).click();
  }
  await visible(true);
  const until = Date.now() + 15000;
  while (allPages().some(p => route(p) === "world") && Date.now() < until) await delay(100);
  assert.equal(allPages().filter(p => route(p) === "world").length, 0, "World WebView was not destroyed");
  assert.equal(await pet.locator(".pet-sprite").getAttribute("data-skin"), "pixel");
  const saved = JSON.parse(readFileSync(file, "utf8"));
  assert.equal(saved.schemaVersion, 1);
  assert.equal(saved.muted, true);
  return saved;
}
async function moveUntil(world, key, attribute, value) {
  await world.locator(".world-screen").focus();
  await world.keyboard.down(key);
  try { await world.locator(`main.world[data-${attribute}="${value}"]`).waitFor({ timeout: 60000 }); }
  finally { await world.keyboard.up(key); }
}
async function press(world, key) {
  await world.locator(".world-screen").focus();
  await world.keyboard.press(key);
}

try {
  await visible(true);
  report.resources.desktop = processInfo();
  seed();
  let world = await open();
  const frozen = await pet.locator(".pet-sprite").evaluate(d => [d.dataset.clip, d.dataset.frame, d.currentSrc]);
  await delay(800);
  assert.deepEqual(await pet.locator(".pet-sprite").evaluate(d => [d.dataset.clip, d.dataset.frame, d.currentSrc]), frozen,
    "Hidden desktop player kept animating during world mode");
  const denial = await world.evaluate(async () => {
    const result = {};
    for (const name of ["start_chat_stream", "save_api_key", "validate_llm_config", "ack_pet_pause", "enter_world"]) {
      try { await window.__TAURI_INTERNALS__.invoke(name, {}); result[name] = "ALLOWED"; }
      catch (e) { result[name] = String(e); }
    }
    return result;
  });
  assert.ok(Object.values(denial).every(text => text === "当前窗口无法使用此操作"));
  await capture(world, "home");
  await moveUntil(world, "d", "action", "door");
  await press(world, "Space");
  await world.locator('main[data-scene="park"]').waitFor();
  await delay(650);
  await capture(world, "walk");
  report.resources.world = processInfo();
  const original = report.resources.world;
  assert.ok(existsSync(installedExe), "The validated Unicode installation path must exist");
  assert.equal(original.exe.toLowerCase(), installedExe.toLowerCase(), "PowerShell path must retain its Unicode characters");
  const second = spawnSync(installedExe, [], { timeout: 15000, windowsHide: true });
  assert.equal(second.status, 0, second.error?.message);
  assert.equal(processInfo().pid, original.pid);
  assert.equal(allPages().filter(p => route(p) === "world").length, 1);
  await world.locator('main[data-paused="false"]').waitFor();
  report.frameIntervals = await world.evaluate(() => new Promise(resolve => {
    const times = []; let previous = 0, frame = 0, done = false;
    const finish = () => {
      if (done) return; done = true; cancelAnimationFrame(frame); clearTimeout(watchdog);
      times.sort((a, b) => a - b); resolve({ samples: times.length,
        medianMs: times[Math.floor(times.length * .5)] ?? null, p95Ms: times[Math.floor(times.length * .95)] ?? null });
    };
    const watchdog = setTimeout(finish, 15000);
    const tick = now => {
      if (done) return;
      if (previous) times.push(now - previous); previous = now;
      if (times.length < 120) frame = requestAnimationFrame(tick);
      else finish();
    }; frame = requestAnimationFrame(tick);
  }));
  assert.ok(report.frameIntervals.samples >= 20, "Foreground scene did not keep rendering");
  await moveUntil(world, "d", "action", "door");
  await press(world, "Space");
  await world.locator('main[data-scene="home"]').waitFor();
  await close(world);

  const furniture = [
    ["sofa", { x: 415, y: 682 }, { x: 600, y: 735 }, "owner", "sit"],
    ["book", { x: 506, y: 482 }, { x: 670, y: 650 }, "owner", "read"],
    ["bed", { x: 1018, y: 523 }, { x: 880, y: 690 }, "dog", "sleep"],
    ["bowl", { x: 1180, y: 605 }, { x: 1008, y: 620 }, "dog", "drink"],
    ["window", { x: 838, y: 470 }, { x: 850, y: 650 }, "window-open", "true"],
  ];
  for (const [action, owner, dog, attribute, result] of furniture) {
    seed("home", owner, dog); world = await open();
    await world.locator(`main[data-action="${action}"]`).waitFor();
    await press(world, "Space");
    await world.locator(`main[data-${attribute}="${result}"]`).waitFor();
    await delay(action === "sofa" ? 1300 : action === "bed" ? 1100 : action === "window" ? 700 : 250);
    await capture(world, action);
    await close(world);
  }

  seed("park", { x: 1010, y: 664 }, { x: 1184, y: 647 });
  world = await open();
  for (const kind of ["pee", "poop"]) {
    await world.getByRole("button", { name: "引导如厕", exact: true }).click();
    await world.locator(`main[data-dog="${kind}"]`).waitFor();
    await delay(850);
    await capture(world, kind);
    await world.locator('main[data-deposits="1"][data-action="cleanup"]').waitFor();
    await press(world, "Space");
    await world.locator('main[data-deposits="0"]').waitFor();
  }
  await capture(world, "cleanup");
  await close(world);

  seed("park", { x: 650, y: 650 }, { x: 600, y: 600 });
  world = await open();
  await world.locator('main[data-intent="chase"]').waitFor();
  await capture(world, "cat");
  await world.getByRole("button", { name: "安静", exact: true }).click();
  await world.locator('main[data-intent="call"]').waitFor();
  await world.locator('main[data-cat="sit"]').waitFor({ timeout: 60000 });
  assert.notEqual(await world.locator("main").getAttribute("data-dog"), "bark");
  await capture(world, "perch");
  await world.getByRole("button", { name: "打开对话", exact: true }).click();
  await world.locator('main[data-paused="true"]').waitFor();
  const chat = await pageFor("chat");
  await chat.locator("textarea").fill("WASD在聊天输入中不会移动主人");
  await chat.locator(".world-entry").click();
  await world.locator('main[data-paused="false"]').waitFor();
  await world.locator('main[data-owner="idle"]').waitFor();
  await world.getByRole("button", { name: "暂停", exact: true }).click();
  await world.getByRole("slider", { name: "犬声音量", exact: true }).press("Home");
  const saved = await close(world, true);
  assert.equal(saved.scene, "park");
  assert.equal(saved.volume, 0, "Native X did not save the most recent slider change");
  world = await open();
  assert.equal(await world.locator("main").getAttribute("data-scene"), "park");
  await capture(world, "restored");
  await close(world, true);
  await delay(2000);
  report.resources.returned = processInfo();
  // Start each route from its own v1 save with unfinished play. Only seed
  // once the previous window has saved and the native WebView has retired.
  const old = neighborhood.legacyFixture();
  seed(old.scene, old.owner, old.dog, old);
  const wardrobe = await neighborhood.exercise({
    open: () => open(false), close, capture, wardrobe: true,
  });
  const stored = await close(wardrobe.page, true);
  assert.equal(stored.neighborhood.serial, 63);
  assert.equal(stored.neighborhood.leash, "hook");
  assert.equal(processInfo().pid, original.pid);
  report.wardrobe = wardrobe.report;
  writeFileSync("captures/world-wardrobe-report.json", JSON.stringify(wardrobe.report, null, 2));
  // Retire the previous WebView and use the real save emitted by a new
  // day. Only its starting clock changes before the night window opens.
  seed(old.scene, old.owner, old.dog, old);
  report.night = await neighborhood.exerciseNight({
    open: () => open(false), close, capture,
    seedNight: initial => seed(initial.scene, initial.owner, initial.dog, initial),
  });
  assert.equal(processInfo().pid, original.pid);
  writeFileSync("captures/world-night-report.json", JSON.stringify(report.night, null, 2));
  // The final route starts from the classic fixture and leaves the court
  // open for the updater, independently of the two completed sleep actions.
  seed(old.scene, old.owner, old.dog, old);
  const result = await neighborhood.exercise({
    open: () => open(false), close, capture,
    chat: async page => {
      await page.getByRole("button", { name: "打开对话", exact: true }).click();
      await page.locator('main[data-paused="true"]').waitFor();
      const chat = await pageFor("chat");
      const before = await neighborhood.position(page);
      await chat.locator("textarea").fill("五景对话输入 WASD Q F G 不应移动或发起竞技");
      await chat.locator("textarea").pressSequentially("wasdfg");
      await delay(550);
      assert.deepEqual(await neighborhood.position(page), before);
      await chat.locator(".world-entry").click();
      await page.waitForFunction(() => document.hasFocus());
      const resume = page.getByRole("button", { name: "继续", exact: true });
      if (await resume.isVisible()) await resume.click();
      await page.locator('main[data-paused="false"]').waitFor();
    },
  });
  world = result.page;
  report.neighborhood = result.report;
  report.resources.court = processInfo();
  assert.equal(report.resources.court.pid, original.pid);
  // Leave a fresh, paused world with an unsaved slider change. The next
  // workflow action must update from this state, rather than closing X first.
  await world.getByRole("button", { name: "暂停", exact: true }).click();
  await world.getByRole("slider", { name: "犬声音量", exact: true }).press("End");
  report.updateExpected = { scene: "S6-001", volume: 1, muted: false };
  writeFileSync("captures/world-native-report.json", JSON.stringify(report, null, 2));
  console.log("Installed world passed classic regression, one pet, both save formats, wardrobe, night rest, neighborhood traversal, pause/chat, native X, save/reopen and second icon launch.");
  console.log(JSON.stringify(report, null, 2));
} catch (error) {
  const world = allPages().find(p => route(p) === "world");
  if (world) await capture(world, "failure").catch(() => {});
  writeFileSync("captures/world-partial-report.json", JSON.stringify(report, null, 2));
  throw error;
} finally {
  await browser.close();
}
