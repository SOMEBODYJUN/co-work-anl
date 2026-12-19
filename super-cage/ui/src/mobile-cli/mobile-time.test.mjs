import test from "node:test";
import assert from "node:assert/strict";
import { timestampMillis, timestampDate } from "../session-time.mjs";

test("mobile session timestamps order Unix seconds and ISO values together", () => {
  const sessions = [
    { id: "old", updated_at: "2025-11-20T08:00:00Z" },
    { id: "new", updated_at: 1763632800 },
    { id: "middle", updated_at: "1763629200" },
  ];
  sessions.sort((a, b) => (timestampMillis(b.updated_at) || 0) - (timestampMillis(a.updated_at) || 0));
  assert.deepEqual(sessions.map((session) => session.id), ["new", "middle", "old"]);
  assert.equal(timestampDate("1763632800").toISOString(), "2025-11-20T10:00:00.000Z");
});
