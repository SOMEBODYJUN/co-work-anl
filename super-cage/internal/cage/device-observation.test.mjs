import assert from "node:assert/strict";
import { test } from "node:test";
import vm from "node:vm";
import { collectDeviceObservation } from "./device-observation.mjs";

test("local observation degrades explicitly when graphics and device labels are unavailable", async () => {
  const context = vm.createContext({ navigator: { userAgent: "test-browser", platform: "test-platform" }, screen: { width: 1920, height: 1080, colorDepth: 24 }, devicePixelRatio: 1, innerWidth: 1280, innerHeight: 720,
    document: { createElement: () => ({ getContext: () => null }) }, setTimeout });
  const result = await vm.runInContext(`(${collectDeviceObservation.toString()})()`, context);
  assert.equal(result.webgl.state, "unavailable");
  assert.equal(result.canvas.state, "unavailable");
  assert.equal(result.webgpu_adapter, "not_exposed");
  assert.equal(result.audio.state, "unavailable");
  assert.equal(result.user_agent, "test-browser");
  assert(!JSON.stringify(result).includes("deviceId"));
});

test("WebGPU distinguishes a restricted document from a missing or accessible adapter", async () => {
  for (const [secure, requestAdapter, expected] of [
    [false, undefined, "insecure_context"],
    [true, async () => null, "unavailable"],
    [true, async () => ({ info: { device: "private-adapter" } }), "available"],
    [true, async () => { throw Error("driver error"); }, "unknown"],
    [true, () => new Promise(() => {}), "unknown"],
  ]) {
    const context = vm.createContext({
      navigator: { gpu: requestAdapter && { requestAdapter } }, isSecureContext: secure,
      screen: {}, devicePixelRatio: 1, innerWidth: 800, innerHeight: 600,
      document: { createElement: () => ({ getContext: () => null }) },
      setTimeout: fn => setTimeout(fn, 5), clearTimeout,
    });
    const result = await vm.runInContext(`(${collectDeviceObservation.toString()})()`, context);
    assert.equal(result.webgpu, Boolean(requestAdapter));
    assert.equal(result.webgpu_adapter, expected);
    assert(!JSON.stringify(result).includes("private-adapter"));
  }
});

test("Canvas privacy failures are reported separately from successful rendering", async () => {
  const context = vm.createContext({ navigator: { userAgent: "test-browser", platform: "test-platform" }, screen: { width: 800, height: 600, colorDepth: 24 }, devicePixelRatio: 1, innerWidth: 800, innerHeight: 600,
    document: { createElement: () => ({ getContext: kind => kind === "2d" ? { fillRect() {}, getImageData() { throw Error("readback blocked"); } } : null }) }, setTimeout });
  const result = await vm.runInContext(`(${collectDeviceObservation.toString()})()`, context);
  assert.equal(result.canvas.state, "blocked");
  assert.equal(result.webgl.state, "unavailable");
});

test("device observation keeps audio labels and canvas fingerprints local", async () => {
  const pixels = new Uint8ClampedArray(96 * 32 * 4);
  const context = vm.createContext({
    navigator: {
      userAgent: "test-browser", platform: "test-platform",
      mediaDevices: { enumerateDevices: async () => [{ kind: "audiooutput", label: "Private USB Headset" }] },
    },
    screen: { width: 800, height: 600, colorDepth: 24 }, devicePixelRatio: 1, innerWidth: 800, innerHeight: 600,
    document: { createElement: () => ({ getContext: kind => kind === "2d" ? {
      fillRect() {}, fillText() {}, getImageData() { return { data: pixels }; },
    } : null }) }, setTimeout, clearTimeout,
  });
  const result = await vm.runInContext(`(${collectDeviceObservation.toString()})()`, context);
  assert.equal(result.audio.count, 1);
  assert.equal(result.audio.labels.length, 0);
  assert.equal(result.canvas.checksum, undefined);
  assert(!JSON.stringify(result).includes("Private USB Headset"));
});
