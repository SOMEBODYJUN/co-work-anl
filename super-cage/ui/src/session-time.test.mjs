import test from "node:test";
import assert from "node:assert/strict";
import { timestampDate, timestampMillis } from "./session-time.mjs";

test("normalizes CLI Unix seconds and browser ISO timestamps", () => {
  assert.equal(timestampMillis(1763600000), 1763600000000);
  assert.equal(timestampMillis("1763600000.5"), 1763600000500);
  assert.equal(timestampMillis("2026-11-20T00:00:00Z"), Date.parse("2026-11-20T00:00:00Z"));
  assert.equal(timestampDate(1763600000).toISOString(), "2025-11-20T00:53:20.000Z");
});

test("rejects missing and malformed timestamps", () => {
  assert.ok(Number.isNaN(timestampMillis(undefined)));
  assert.ok(Number.isNaN(timestampMillis("not-a-date")));
  assert.equal(timestampDate("not-a-date"), null);
});
