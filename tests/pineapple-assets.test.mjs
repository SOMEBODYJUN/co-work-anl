// No npm install needed. Decode only alpha from the 8-bit non-interlaced RGBA frames.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import { test } from "node:test";
import { inflateSync } from "node:zlib";

const root = new URL("../integrations/pineapple/src/assets/pet/", import.meta.url);
const width = 512;
const actions = ["happy", "hissing", "petting", "sitting", "sleeping", "walking"];

function paeth(a, b, c) {
  const p = a + b - c;
  const da = Math.abs(p - a), db = Math.abs(p - b), dc = Math.abs(p - c);
  return da <= db && da <= dc ? a : db <= dc ? b : c;
}

function alphaChannel(png) {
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
  const size = width * (width * 4 + 1);
  const raw = inflateSync(Buffer.concat(chunks), { maxOutputLength: size });
  assert.equal(raw.length, size);
  const alpha = new Uint8Array(width * width);
  for (let y = 0; y < width; y++) {
    const start = y * (4 * width + 1);
    const filter = raw[start];
    assert.ok(filter <= 4);
    for (let x = 0; x < width; x++) {
      const index = y * width + x;
      const left = x ? alpha[index - 1] : 0;
      const above = y ? alpha[index - width] : 0;
      const diagonal = x && y ? alpha[index - width - 1] : 0;
      const predictor = filter === 0 ? 0 : filter === 1 ? left : filter === 2 ? above
        : filter === 3 ? (left + above) >> 1 : paeth(left, above, diagonal);
      alpha[index] = raw[start + 4 * (x + 1)] + predictor;
    }
  }
  return alpha;
}

test("all actions have eight distinct silhouettes, a transparent margin and anchored feet", () => {
  assert.deepEqual(readdirSync(root).sort(), actions);
  const seen = new Set();
  for (const action of actions) {
    const dir = new URL(action + "/", root);
    const files = Array.from({ length: 8 }, (_, index) => "0" + index + ".png");
    assert.deepEqual(readdirSync(dir).sort(), files);
    for (const name of files) {
      const label = action + "/" + name;
      const alpha = alphaChannel(readFileSync(new URL(name, dir)));
      const fraction = alpha.reduce((sum, value) => sum + value, 0) / (255 * alpha.length);
      assert.ok(fraction > 0.20 && fraction < 0.45, label + " coverage " + fraction);
      const baseline = Math.floor(alpha.findLastIndex(a => a >= 128) / width);
      assert.ok(Math.abs(baseline - 477) <= 1, label + " baseline " + baseline);
      assert.ok(!alpha.some((a, i) => a && (i % width < 16 || i % width >= width - 16
        || i < width * 16 || i >= width * (width - 16))), label + " margin");
      const hash = createHash("sha256").update(alpha).digest("hex");
      assert.ok(!seen.has(hash), label + " repeats a silhouette");
      seen.add(hash);
    }
  }
});
