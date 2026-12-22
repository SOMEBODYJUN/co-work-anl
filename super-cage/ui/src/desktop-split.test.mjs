import assert from "node:assert/strict";
import test from "node:test";
import { dividerSize, desktopSplitBounds, desktopFraction, desktopDragFraction } from "./desktop-split.mjs";

const layout = (width, height, headerHeight = 44) => desktopSplitBounds({ width, height, headerHeight });

test("narrow desktops stack only when a pair of valid side-by-side screens would not be lost", () => {
  const height = 2 * (240 + 44) + dividerSize;
  assert.equal(layout(720 + dividerSize, height).stacked, false);
  assert.equal(layout(680, height).stacked, true);
  assert.equal(layout(680, height - 1).stacked, false);
  assert.equal(layout(680, height, 44.25).stacked, false, "round fractional header height up");
  assert.equal(layout(640 + dividerSize, 530).stacked, false);
  assert.equal(layout(639 + dividerSize, 530).stacked, true);
});

test("every feasible split keeps a 320x240 guest viewport at both divider limits", () => {
  for (const width of [320, 630, 650, 690.5, 729, 730, 940, 1280.5, 2400]) {
    for (const height of [390, 574, 590, 620.5, 840, 1600]) {
      const header = 52;
      const { stacked, extent, min } = layout(width, height, header);
      const smallest = Math.min(desktopFraction(0, min), 1 - desktopFraction(1, min)) * extent;
      assert.ok((stacked ? width : smallest) >= 320 - 1e-8);
      assert.ok((stacked ? smallest : height) - header >= 240 - 1e-8);
    }
  }
});

test("short stacked windows scroll instead of rescaling both guests below their minimum height", () => {
  const { stacked, extent, rowFloor, min } = layout(586, 532, 44);
  assert.equal(stacked, true);
  assert.equal(rowFloor, 284);
  assert.equal(extent, 568);
  assert.equal(min, 0.5);
  assert.equal(extent + dividerSize - 532, 46);
  assert.equal(layout(586, 760).extent, 750);
  assert.equal(layout(1024, 532).rowFloor, 0, "wide split tracks remain independent of the toolbar height");
});

test("dragging starts at the visible limit and resizing leaves the saved proportion intact", () => {
  const saved = 0.68;
  const { min, extent } = layout(910, 800);
  const fraction = desktopFraction(saved, min);
  assert.ok(fraction < saved);
  const drag = { start: 580, fraction, extent, min };
  assert.equal(desktopDragFraction(drag, 581), fraction);
  assert.equal(desktopDragFraction(drag, 900), fraction);
  assert.equal(desktopDragFraction(drag, 535), fraction - 45 / extent);
  assert.equal(desktopDragFraction(drag, -100), min);
  assert.equal(desktopFraction(saved, layout(1680, 860).min), saved);
});

test("damaged settings and zero-size transition frames have finite split bounds", () => {
  const { min, extent } = layout(0, 0);
  assert.equal(min, 0.5);
  assert.ok(extent > 0);
  for (const value of [undefined, NaN, null, "0.62", Infinity, {}])
    assert.equal(desktopFraction(value, 0.25), 0.5);
  assert.equal(desktopFraction(2, 0.25), 0.75);
  assert.equal(desktopFraction(-2, 0.25), 0.25);
});
