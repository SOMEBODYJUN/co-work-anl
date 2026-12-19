import test from "node:test";
import assert from "node:assert/strict";
import { audioInputHeaderMatches, pcm16 } from "./audio-input.js";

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
