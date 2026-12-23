// Exercise the real workbench, Web Audio and WebSocket message flow. Capture
// comes from a generated tone, never a physical device or a logged-in guest.
import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const connections = [];
const { browser, page, errors } = await createWorkbench({
  mockWebSockets: false,
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13", keyboard: "native" });
    await page.addInitScript(() => {
      localStorage.setItem("cage.audio", JSON.stringify({ muted: true }));
      window.tracks = [];
      Object.defineProperty(navigator, "mediaDevices", { value: {
        async getUserMedia() {
          if (window.denyMicrophone) throw new DOMException("Permission denied", "NotAllowedError");
          const audio = new AudioContext({ sampleRate: 48000 });
          const tone = audio.createOscillator(), target = audio.createMediaStreamDestination();
          tone.connect(target);
          tone.start();
          await audio.resume();
          window.tracks.push(target.stream.getAudioTracks()[0]);
          return target.stream;
        },
      } });
    });
    await page.routeWebSocket("**/api/**", socket => {
      if (!socket.url().includes("/audio/input")) return socket.close();
      const connection = { closed: false, frames: [], socket };
      connections.push(connection);
      socket.onMessage(data => connection.frames.push(data));
      socket.onClose(() => { connection.closed = true; });
    });
  },
});

const wait = async condition => {
  const deadline = Date.now() + 5000;
  while (!condition() && Date.now() < deadline) await new Promise(resolve => setTimeout(resolve, 25));
  assert.ok(condition(), "microphone state did not settle");
};
const button = name => page.getByRole("button", { name, exact: true });
const setVisible = visible => page.evaluate(value => {
  window.cageWindowVisible = value;
  window.dispatchEvent(new Event("cage-window-visibility"));
}, visible);
const start = async () => {
  const count = connections.length;
  await button("开启麦克风").click();
  await button("取消开启麦克风").waitFor();
  await wait(() => connections.length === count + 1);
  return connections.at(-1);
};
const stopped = async current => {
  await button("开启麦克风").waitFor();
  await wait(() => current.closed);
  assert.ok(await page.evaluate(() => window.tracks.every(track => track.readyState === "ended")));
};
page.setDefaultTimeout(8000);
try {
  await button("开启麦克风").waitFor();
  assert.equal(await page.evaluate(() => window.tracks.length), 0);
  await page.evaluate(() => { window.denyMicrophone = true; });
  await button("开启麦克风").click();
  await page.getByText(/麦克风权限未授予.*Windows/).waitFor();
  assert.equal(connections.length, 0);
  assert.equal(await page.evaluate(() => window.tracks.length), 0);
  await page.evaluate(() => { window.denyMicrophone = false; });
  const pending = await start();
  await button("取消开启麦克风").click();
  await stopped(pending);
  assert.deepEqual(pending.frames, []);
  for (const action of ["deactivate", "minimize", "button"]) {
    const current = await start();
    assert.deepEqual(current.frames, []);
    current.socket.send(JSON.stringify({ format: "s16le", sample_rate: 48000, channels: 1, kind: "microphone" }));
    await button("关闭麦克风").waitFor();
    await wait(() => current.frames.some(data => Buffer.isBuffer(data) && data.length === 8192 && data.some(x => x !== 0)));
    if (action === "deactivate") await page.evaluate(() => window.dispatchEvent(new Event("cage-window-deactivated")));
    else if (action === "minimize") await setVisible(false);
    else await button("关闭麦克风").click();
    await stopped(current);
    if (action === "minimize") {
      const count = connections.length;
      // The DOM remains visible in this host-only minimize fixture.
      await button("开启麦克风").click();
      await setVisible(true);
      await button("开启麦克风").waitFor();
      assert.equal(connections.length, count, "restoring the window must not start another capture");
    }
  }
  assert.deepEqual(errors, []);
  console.log("PASS: microphone permission denial, retry, no audio before handshake, cancellation, deactivation, minimize, restore and manual stop");
} catch (error) {
  console.error({ errors, panel: await page.getByRole("contentinfo").innerText().catch(() => "") });
  throw error;
} finally { await browser.close(); }
