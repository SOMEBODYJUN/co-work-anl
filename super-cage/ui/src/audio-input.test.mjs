import test from "node:test";
import assert from "node:assert/strict";
import { AudioInput, audioInputHeaderMatches, pcm16 } from "./audio-input.js";
import { getClientContext, setClientContext } from "./client-context.mjs";

test("microphone PCM conversion emits bounded mono s16le at 48 kHz", () => {
  const input = new Float32Array([1, -1, 0]);
  const data = pcm16(input, 48_000);
  assert.equal(data.byteLength, 6);
  const view = new Int16Array(data);
  assert.deepEqual([...view], [32767, -32768, 0]);
});

test("microphone PCM conversion resamples lower input rates", () => {
  const data = pcm16(new Float32Array([0, 0.5, 1]), 24_000);
  assert.equal(data.byteLength, 12);
  assert.ok(new Int16Array(data)[2] > 0);
});

test("microphone becomes ready only for the guest's declared format", () => {
  assert.equal(audioInputHeaderMatches({ format: "s16le", sample_rate: 48_000, channels: 1, kind: "microphone" }), true);
  assert.equal(audioInputHeaderMatches({ format: "s16le", sample_rate: 44_100, channels: 1, kind: "microphone" }), false);
  assert.equal(audioInputHeaderMatches({ format: "s16le", sample_rate: 48_000, channels: 2, kind: "microphone" }), false);
  assert.equal(audioInputHeaderMatches({ format: "s16le", sample_rate: 48_000, channels: 1, kind: "output" }), false);
});

function fixture(t, { resume, request, failContext } = {}) {
  const context = getClientContext();
  const sockets = [], tracks = [], states = [], errors = [];
  const input = new AudioInput(state => states.push(state), error => errors.push(error));
  const node = () => ({ connect() {}, disconnect() {}, gain: {} });
  const globals = {
    navigator: { mediaDevices: { getUserMedia: async () => {
      const track = { stops: 0, stop() { this.stops++; } };
      tracks.push(track);
      await request?.();
      return { getTracks: () => [track] };
    } } },
    location: new URL("http://localhost/"),
    AudioContext: class {
      constructor() { if (failContext) throw new Error("context failed"); }
      sampleRate = 48_000;
      resume = async () => resume?.();
      close = async () => {};
      createMediaStreamSource = node;
      createScriptProcessor = node;
      createGain = node;
    },
    WebSocket: class {
      static OPEN = 1;
      readyState = 1;
      sent = [];
      constructor() { sockets.push(this); }
      send(value) { this.sent.push(value); }
      close() { this.readyState = 3; }
      accept() {
        this.onmessage({ data: JSON.stringify({ format: "s16le", sample_rate: 48_000, channels: 1, kind: "microphone" }) });
      }
    },
  };
  for (const [name, value] of Object.entries(globals)) {
    const previous = Object.getOwnPropertyDescriptor(globalThis, name);
    Object.defineProperty(globalThis, name, { value, configurable: true });
    t.after(() => {
      if (previous) Object.defineProperty(globalThis, name, previous);
      else delete globalThis[name];
    });
  }
  t.after(() => { input.close(); setClientContext(context); });
  return { input, sockets, tracks, states, errors };
}

for (const step of ["request", "resume"]) {
  test("cancel at " + step + " cannot attach an old device to a later capture", async t => {
    let proceed, reached;
    const waiting = new Promise(resolve => { reached = resolve; });
    const { input, tracks, sockets } = fixture(t, {
      [step]: () => { if (!proceed) return new Promise(resolve => { proceed = resolve; reached(); }); },
    });
    const first = input.start();
    await waiting;
    input.stop();
    await input.start();
    proceed();
    await first;
    assert.equal(sockets.length, 1);
    assert.deepEqual(tracks.map(track => track.stops), [1, 0]);
    sockets[0].accept();
    assert.equal(input.active, true);
    input.stop();
    assert.deepEqual(tracks.map(track => track.stops), [1, 1]);
  });
}

test("a failed audio context releases the acquired device", async t => {
  const { input, tracks, sockets, states } = fixture(t, { failContext: true });
  await input.start();
  assert.equal(tracks[0].stops, 1);
  assert.equal(sockets.length, 0);
  assert.equal(states.at(-1), "error");
});

test("a missing guest handshake times out and a late reply cannot re-open the mic", async t => {
  t.mock.timers.enable({ apis: ["setTimeout"] });
  const { input, tracks, sockets, states, errors } = fixture(t);
  await input.start();
  await input.start();
  assert.equal(sockets.length, 1);
  t.mock.timers.tick(12_001);
  sockets[0].accept();
  assert.equal(tracks[0].stops, 1);
  assert.equal(states.at(-1), "idle");
  assert.match(errors.at(-1), /超时/);
});

for (const cause of ["track", "connection", "stalled", "stop"]) {
  test("only a live acknowledged microphone sends PCM, and closes on " + cause, async t => {
    const { input, tracks, sockets, states } = fixture(t);
    await input.start();
    const socket = sockets[0], processor = input.processor;
    const frame = () => processor.onaudioprocess({ inputBuffer: { getChannelData: () => new Float32Array([1, -1]) } });
    frame();
    assert.equal(socket.sent.length, 0);
    socket.accept();
    frame();
    assert.deepEqual([...new Int16Array(socket.sent[0])], [32767, -32768]);
    if (cause === "track") tracks[0].onended();
    if (cause === "connection") setClientContext({ connection_id: "another" });
    if (cause === "stalled") socket.bufferedAmount = 100_000;
    if (cause === "stop") input.stop();
    frame();
    assert.equal(socket.sent.length, 1);
    assert.equal(socket.readyState, 3);
    assert.equal(states.at(-1), "idle");
    assert.equal(tracks[0].stops, 1);
  });
}
