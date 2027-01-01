import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { inflateSync } from "node:zlib";

const root = new URL("../integrations/pineapple-world/", import.meta.url);
const manifest = JSON.parse(readFileSync(new URL("world.json", root), "utf8"));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");

function png(name) {
  const bytes = readFileSync(new URL(name, root));
  assert.equal(bytes.subarray(0, 8).toString("hex"), "89504e470d0a1a0a");
  const width = bytes.readUInt32BE(16), height = bytes.readUInt32BE(20);
  assert.equal(bytes[24], 8);
  assert.equal(bytes[25], 6, name + " must have true transparency");
  assert.equal(bytes[28], 0);
  assert.ok(width * height <= 24 * 1024 * 1024, name + " decoded budget");
  const chunks = [];
  for (let offset = 8; offset < bytes.length;) {
    const size = bytes.readUInt32BE(offset);
    assert.ok(offset + size + 12 <= bytes.length, name + " truncated chunk");
    if (bytes.toString("ascii", offset + 4, offset + 8) === "IDAT") {
      chunks.push(bytes.subarray(offset + 8, offset + 8 + size));
    }
    offset += size + 12;
  }
  const stride = width * 4;
  const raw = inflateSync(Buffer.concat(chunks), { maxOutputLength: height * (stride + 1) });
  assert.equal(raw.length, height * (stride + 1));
  const pixels = new Uint8Array(width * height * 4);
  for (let y = 0; y < height; y++) {
    const line = y * (stride + 1), filter = raw[line];
    assert.ok(filter <= 4);
    for (let x = 0; x < stride; x++) {
      const i = y * stride + x;
      const left = x >= 4 ? pixels[i - 4] : 0;
      const above = y ? pixels[i - stride] : 0;
      const diagonal = y && x >= 4 ? pixels[i - stride - 4] : 0;
      const p = left + above - diagonal;
      const dl = Math.abs(p - left), da = Math.abs(p - above), dd = Math.abs(p - diagonal);
      const paeth = dl <= da && dl <= dd ? left : da <= dd ? above : diagonal;
      const predicted = filter === 0 ? 0 : filter === 1 ? left : filter === 2 ? above
        : filter === 3 ? (left + above) >> 1 : paeth;
      pixels[i] = raw[line + x + 1] + predicted;
    }
  }
  return { pixels, width, height };
}

const atlas = png("actors.png");
function crop(frame) {
  assert.ok([frame.x, frame.y, frame.w, frame.h].every(Number.isInteger));
  assert.ok(frame.x >= 0 && frame.y >= 0 && frame.w > 0 && frame.h > 0);
  assert.ok(frame.x + frame.w <= atlas.width && frame.y + frame.h <= atlas.height);
  const out = new Uint8Array(frame.w * frame.h * 4);
  let visible = 0, clear = 0;
  for (let y = 0; y < frame.h; y++) {
    const start = ((frame.y + y) * atlas.width + frame.x) * 4;
    out.set(atlas.pixels.subarray(start, start + frame.w * 4), y * frame.w * 4);
  }
  for (let i = 0; i < out.length; i += 4) {
    if (out[i + 3] >= 128) visible++;
    if (out[i + 3] === 0) { clear++; out[i] = out[i + 1] = out[i + 2] = 0; }
  }
  return { hash: digest(out), visible, clear, count: frame.w * frame.h };
}

test("Every actor frame is bounded, visible and has transparent margins", () => {
  assert.equal(manifest.schemaVersion, 1);
  assert.equal(manifest.width, 1536);
  assert.equal(manifest.height, 1024);
  for (const [actor, clips] of Object.entries(manifest.actors)) {
    for (const [clip, { frames }] of Object.entries(clips)) {
      for (const [i, frame] of frames.entries()) {
        const info = crop(frame), label = `${actor}/${clip}/${i}`;
        assert.ok(info.visible > info.count * 0.015, label + " is empty");
        assert.ok(info.clear > info.count * 0.05, label + " has a baked opaque matte");
        assert.ok(frame.ax >= 0 && frame.ax <= frame.w && frame.ay >= 0 && frame.ay <= frame.h, label);
      }
    }
  }
});

test("Four-sided walks contain actual changing frames and independent dog sides", () => {
  for (const actor of ["owner", "dog"]) {
    for (const direction of ["Down", "Up", "Left", "Right"]) {
      const frames = manifest.actors[actor]["walk" + direction].frames;
      assert.ok(frames.length >= 4, actor + direction + " needs a walking cycle");
      assert.ok(new Set(frames.map(frame => crop(frame).hash)).size >= 3,
        actor + direction + " must not be repeated still images");
    }
  }
  const left = new Set(manifest.actors.dog.walkLeft.frames.map(frame => crop(frame).hash));
  for (const frame of manifest.actors.dog.walkRight.frames) {
    assert.ok(!left.has(crop(frame).hash), "Dog left/right must use independent art");
  }
});

test("Furniture occlusion atlas decodes with transparent pixels", () => {
  const overlay = png("overlays.png");
  assert.ok(Object.keys(manifest.overlays).length >= 3);
  let transparent = false;
  for (let i = 3; i < overlay.pixels.length; i += 4) {
    if (overlay.pixels[i] === 0) { transparent = true; break; }
  }
  assert.ok(transparent, "Furniture layers need genuine alpha for character occlusion");
});
