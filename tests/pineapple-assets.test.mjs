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
const manifest = JSON.parse(readFileSync(new URL("pet-motion/manifest.json", root), "utf8"));
const clips = ["sitting", "walking", "walkingLeft", "sleeping", "happy", "petting", "hissing",
  "sitStand", "standSit", "standRight", "rightStand", "standLeft", "leftStand", "sitSleep", "sleepSit"];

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

function inspect(rgba, style, label, transition = false) {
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
  assert.ok(coverage > (transition ? 0.05 : classic ? 0.20 : 0.07) && coverage < 0.50,
    label + " coverage " + coverage);
  assert.ok(Math.abs(bottom - 477) <= (classic ? 1 : 3), label + " baseline " + bottom);
  return { silhouette: digest(alpha), visible: digest(rgba), width: right - left + 1,
    height: bottom - top + 1, left, top, right, bottom, coverage };
}

test("the only styles are the original illustrations, realistic and pixel", () => {
  assert.deepEqual(readdirSync(root).sort(), ["pet", "pet-motion", "pet-skins"]);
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

function allFiles(directory, prefix = "") {
  return readdirSync(directory, { withFileTypes: true }).flatMap(item => {
    const relative = prefix + item.name;
    assert.ok(!item.isSymbolicLink(), relative + " cannot be a link");
    return item.isDirectory() ? allFiles(new URL(item.name + "/", directory), relative + "/") : [relative];
  });
}

test("the manifest includes both directions, every connection, exact endpoints and all deployed files", () => {
  assert.equal(manifest.schemaVersion, 1);
  assert.deepEqual(Object.keys(manifest.skins).sort(), Object.keys(styles).sort());
  const deployed = new Set(["pet-motion/manifest.json"]);
  for (const [skin, base] of Object.entries(styles)) {
    for (const action of actions) for (const file of files) deployed.add(base + action + "/" + file);
    const motion = manifest.skins[skin];
    const metadata = new Map();
    for (const clip of clips) assert.ok(motion[clip], skin + " missing " + clip);
    for (const [name, clip] of Object.entries(motion)) {
      const label = skin + "/" + name;
      assert.ok(clip.frames.length >= 2 && clip.frames.length <= 120, label + " frame count");
      assert.ok(Number.isFinite(clip.fps) && clip.fps >= 1 && clip.fps <= 60, label + " fps");
      assert.ok(Math.abs(clip.durationMs - clip.frames.length * 1000 / clip.fps) <= 1, label + " duration");
      if (actions.includes(name) || name === "walkingLeft") assert.equal(clip.frames.length, 8, label);
      for (const [index, frame] of clip.frames.entries()) {
        const target = frame.file;
        assert.match(target, /^[A-Za-z0-9_/-]+\.png$/);
        assert.ok(target.startsWith(base) || target.startsWith("pet-motion/" + skin + "/"), label + " crossed skins");
        deployed.add(target);
        if (!metadata.has(target)) metadata.set(target,
          inspect(decodeFrame(readFileSync(new URL(target, root))), skin, target, true));
        const bounds = metadata.get(target);
        assert.equal(frame.anchor.length, 2, label);
        const [x, y] = frame.anchor;
        assert.ok(Number.isFinite(x) && x >= bounds.left - 4 && x <= bounds.right + 4, label + " support x");
        assert.ok(Number.isFinite(y) && Math.abs(y - bounds.bottom) <= 8, label + " support y");
        assert.match(frame.phase, /^[A-Za-z][A-Za-z0-9_-]{0,31}$/);
        assert.ok(Number.isFinite(frame.dx) && frame.dx >= 0 && frame.dx <= 128, label + "/" + index + " stride");
        if (name !== "walking" && name !== "walkingLeft") assert.equal(frame.dx, 0, label + " moved during transition");
      }
    }
    const first = name => motion[name].frames[0].file;
    const last = name => motion[name].frames.at(-1).file;
    assert.equal(first("sitStand"), first("sitting"), skin + " sit→stand entry");
    assert.equal(last("standSit"), first("sitting"), skin + " stand→sit exit");
    assert.equal(first("sitSleep"), first("sitting"), skin + " sit→sleep entry");
    assert.equal(last("sleepSit"), first("sitting"), skin + " sleep→sit exit");
    assert.equal(last("sitSleep"), first("sleeping"), skin + " sleep entry");
    assert.equal(first("sleepSit"), first("sleeping"), skin + " sleep exit");
    for (const name of ["standSit", "standRight", "standLeft"]) {
      assert.equal(first(name), last("sitStand"), skin + " neutral stand " + name);
    }
    for (const [loop, enter, leave, direction] of [
      ["walking", "standRight", "rightStand", "right"],
      ["walkingLeft", "standLeft", "leftStand", "left"],
    ]) {
      assert.equal(motion[loop].direction, direction, skin + " direction");
      assert.equal(motion[loop].frames[0].phase, "plant", skin + " stoppable phase");
      assert.ok(motion[loop].frames.some(frame => frame.dx > 0), skin + " missing measured stride");
      assert.equal(last(enter), first(loop), skin + " turn→walk");
      assert.equal(first(leave), first(loop), skin + " walk→stop");
      assert.equal(last(leave), last("sitStand"), skin + " stop→stand");
    }
    const leftFrames = new Set(motion.walkingLeft.frames.map(frame => frame.file));
    assert.ok(motion.walking.frames.every(frame => !leftFrames.has(frame.file)), skin + " reused one direction");
    const right = decodeFrame(readFileSync(new URL(first("walking"), root)));
    const left = decodeFrame(readFileSync(new URL(first("walkingLeft"), root)));
    let difference = 0;
    for (let y = 0; y < width; y++) for (let x = 0; x < width; x++) {
      const a = (y * width + x) * 4, b = (y * width + width - 1 - x) * 4;
      if (right[a + 3] || left[b + 3]) {
        for (let channel = 0; channel < 4; channel++) difference += Math.abs(right[a + channel] - left[b + channel]);
      }
    }
    assert.ok(difference > 0, skin + " left view is only a whole-image mirror");
  }
  assert.deepEqual(allFiles(root).sort(), [...deployed].sort(), "unlisted or missing assets");
});
