// No npm install needed. Decode the visible RGBA pixels, not the encoder's compressed bytes.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import { test } from "node:test";
import { inflateSync } from "node:zlib";

const root = new URL("../integrations/pineapple/src/assets/", import.meta.url);
const width = 512;
const actions = ["happy", "hissing", "petting", "sitting", "sleeping", "walking"];
const styles = { illustrated: "pet/", realistic: "pet-skins/realistic/", pixel: "pet-skins/pixel/" };
const files = Array.from({ length: 8 }, (_, index) => "0" + index + ".png");
const digest = bytes => createHash("sha256").update(bytes).digest("hex");

function paeth(a, b, c) {
  const p = a + b - c;
  const da = Math.abs(p - a), db = Math.abs(p - b), dc = Math.abs(p - c);
  return da <= db && da <= dc ? a : db <= dc ? b : c;
}

function decodeFrame(png) {
  assert.equal(png.subarray(0, 29).toString("hex"),
    "89504e470d0a1a0a0000000d4948445200000200000002000806000000");
  const chunks = [];
  for (let offset = 8; offset < png.length;) {
    const end = offset + 8 + png.readUInt32BE(offset);
    if (png.toString("ascii", offset + 4, offset + 8) === "IDAT") {
      chunks.push(png.subarray(offset + 8, end));
    }
    offset = end + 4;
  }
  const stride = width * 4;
  const size = width * (stride + 1);
  const raw = inflateSync(Buffer.concat(chunks), { maxOutputLength: size });
  assert.equal(raw.length, size);
  const rgba = new Uint8Array(width * stride);
  for (let y = 0; y < width; y++) {
    const start = y * (stride + 1);
    const filter = raw[start];
    assert.ok(filter <= 4);
    for (let x = 0; x < stride; x++) {
      const i = y * stride + x;
      const left = x >= 4 ? rgba[i - 4] : 0;
      const above = y ? rgba[i - stride] : 0;
      const diagonal = x >= 4 && y ? rgba[i - stride - 4] : 0;
      const predictor = filter === 0 ? 0 : filter === 1 ? left : filter === 2 ? above
        : filter === 3 ? (left + above) >> 1 : paeth(left, above, diagonal);
      rgba[i] = raw[start + 1 + x] + predictor;
    }
  }
  return rgba;
}

function inspect(rgba, style, label) {
  const pixels = new Uint32Array(rgba.buffer);
  const alpha = new Uint8Array(pixels.length);
  let sum = 0, left = width, top = width, right = -1, bottom = -1;
  for (let i = 0; i < pixels.length; i++) {
    const x = i % width, y = Math.floor(i / width);
    const a = alpha[i] = rgba[4 * i + 3];
    if (!a) pixels[i] = 0; // Hidden RGB must not disguise a duplicate frame.
    if (a && (x < 16 || x >= width - 16 || y < 16 || y >= width - 16)) {
      assert.fail(label + " margin at " + [x, y]);
    }
    if (style === "pixel") {
      // A 128-cell grid at 4x scale, offset down two pixels to anchor the paws at y=477.
      if ((a !== 0 && a !== 255) || (x % 4 && pixels[i] !== pixels[i - 1])
          || (y && y % 4 !== 2 && pixels[i] !== pixels[i - width])) {
        assert.fail(label + " anti-aliased or off-grid pixel at " + [x, y]);
      }
    }
    sum += a;
    if (a < 128) continue;
    left = Math.min(left, x);
    right = Math.max(right, x);
    top = Math.min(top, y);
    bottom = y;
  }
  const coverage = sum / (255 * pixels.length);
  const classic = style === "illustrated";
  assert.ok(coverage > (classic ? 0.20 : 0.07) && coverage < (classic ? 0.45 : 0.40),
    label + " coverage " + coverage);
  assert.ok(Math.abs(bottom - 477) <= (classic ? 1 : 3), label + " baseline " + bottom);
  return { silhouette: digest(alpha), visible: digest(rgba), width: right - left + 1,
    height: bottom - top + 1, bottom, coverage };
}

test("the only styles are the original illustrations, realistic and pixel", () => {
  assert.deepEqual(readdirSync(root).sort(), ["pet", "pet-skins"]);
  assert.deepEqual(readdirSync(new URL("pet-skins/", root)).sort(), ["pixel", "realistic"]);
});

const visibleFrames = new Map();
for (const [style, path] of Object.entries(styles)) {
  test(style + " has six complete actions, distinct frames, clear margins and anchored paws", () => {
    const folder = new URL(path, root);
    assert.deepEqual(readdirSync(folder).sort(), actions);
    const silhouettes = new Set();
    for (const action of actions) {
      const dir = new URL(action + "/", folder);
      assert.deepEqual(readdirSync(dir).sort(), files);
      const frames = files.map(name => {
        const label = path + action + "/" + name;
        const frame = inspect(decodeFrame(readFileSync(new URL(name, dir))), style, label);
        assert.ok(!visibleFrames.has(frame.visible), label + " duplicates " + visibleFrames.get(frame.visible));
        visibleFrames.set(frame.visible, label);
        if (style === "illustrated") {
          assert.ok(!silhouettes.has(frame.silhouette), label + " repeats a silhouette");
          silhouettes.add(frame.silhouette);
        }
        return frame;
      });
      if (style === "illustrated") continue;
      // Compare poses only within one action. A sleeping dog is naturally shorter.
      for (const key of ["width", "height", "coverage"]) {
        const values = frames.map(frame => frame[key]);
        assert.ok(Math.max(...values) <= 1.35 * Math.min(...values), path + action + " unstable " + key);
      }
      const feet = frames.map(frame => frame.bottom);
      assert.ok(Math.max(...feet) - Math.min(...feet) <= 3, path + action + " feet drift");
    }
  });
}
