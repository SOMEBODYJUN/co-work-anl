import test from "node:test";
import assert from "node:assert/strict";
import { browserHeartbeatTimeout, browserStreamExpired } from "./browser-stream.mjs";

test("a recent named heartbeat keeps the browser stream healthy", () => {
  assert.equal(browserStreamExpired(10_000, 10_000 + browserHeartbeatTimeout - 1), false);
});

test("a missing or stale heartbeat marks the stream for snapshot recovery", () => {
  assert.equal(browserStreamExpired(Number.NaN, 10_000), true);
  assert.equal(browserStreamExpired(10_000, 10_000 + browserHeartbeatTimeout), true);
});
