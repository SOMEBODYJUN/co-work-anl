// Reserve the real header above each guest's 320 x 240 minimum viewport.
// Prefer 360px columns for the toolbar. On a short window keep two 320px
// columns if stacking would leave the bottom of the guest out of reach.
export const dividerSize = 10;

export function desktopSplitBounds({ width, height, headerHeight }) {
  const columns = Math.max(1, width - dividerSize);
  const rows = Math.max(1, height - dividerSize);
  const minHeight = Math.ceil(headerHeight) + 240;
  const stacked = columns < 720 && (rows >= 2 * minHeight || columns < 640);
  // If neither arrangement fits, keep both rows at a readable size.
  // The workspace scrolls vertically without scaling both desktops down.
  const rowFloor = stacked ? minHeight : 0;
  const extent = stacked ? Math.max(rows, 2 * rowFloor) : columns;
  const minimum = stacked ? minHeight : 320;
  return { stacked, rowFloor, extent, min: Math.min(0.5, Math.max(0.25, minimum / extent)) };
}

export function desktopFraction(value, min) {
  return Number.isFinite(value) ? Math.min(1 - min, Math.max(min, value)) : 0.5;
}

export function desktopLayout(value, min) {
  const chatgpt = desktopFraction(value, min) * 100;
  return { chatgpt, firefox: 100 - chatgpt };
}
