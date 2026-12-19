import assert from "node:assert/strict";
import test from "node:test";
import { matchesPreviousJob } from "./job-previous.mjs";

test("an absent previous job never matches an idle status", () => {
  assert.equal(matchesPreviousJob(undefined, undefined), false);
  assert.equal(matchesPreviousJob(undefined, ""), false);
});

test("a real previous job still shields its replacement poll", () => {
  assert.equal(matchesPreviousJob("job-1", "job-1"), true);
  assert.equal(matchesPreviousJob("job-2", "job-1"), false);
});
