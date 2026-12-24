import test from "node:test";
import assert from "node:assert/strict";
import { developerProjectWork } from "./developer-home-state.mjs";

const groups = [
  { workspace: "D:\\game", folders: ["D:\\game", "D:\\assets"] },
  { workspace: "D:\\analysis", folders: ["D:\\analysis"] },
];

test("current work includes grouped project folders and excludes a different project", () => {
  const tabs = [
    { id: "shell", kind: "terminal", workspace: "D:\\game" },
    { id: "asset", kind: "terminal", workspace: "D:\\assets" },
    { id: "other", kind: "terminal", workspace: "D:\\analysis" },
    { id: "closed", kind: "terminal", workspace: "D:\\game", closed: true },
    { id: "editor", kind: "editor", workspace: "D:\\game" },
  ];
  const sessions = [
    { id: "own", workspace: "D:\\assets", title: "Build", updated_at: 5 },
    { id: "other", workspace: "D:\\analysis", title: "Report", updated_at: 10 },
  ];
  const work = developerProjectWork("D:\\assets", groups, tabs, sessions);
  assert.deepEqual(work.terminals.map(tab => tab.id), ["shell", "asset"]);
  assert.deepEqual(work.recent.map(session => session.id), ["own"]);
});

test("an already open CLI session appears once while a closed tab leaves its session resumable", () => {
  const tabs = [
    { id: "one", kind: "terminal", cli_session_id: "session-one", workspace: "D:\\game" },
    { id: "two", kind: "terminal", cli_session_id: "session-two", workspace: "D:\\game", closed: true },
  ];
  const sessions = [
    { id: "session-one", workspace: "D:\\game", title: "One" },
    { id: "session-two", workspace: "D:\\game", title: "Two" },
  ];
  const work = developerProjectWork("D:\\game", groups, tabs, sessions);
  assert.deepEqual(work.terminals.map(tab => tab.id), ["one"]);
  assert.deepEqual(work.recent.map(session => session.id), ["session-two"]);
});

test("the selected project's older work is not hidden by five newer sessions from another project", () => {
  const sessions = Array.from({ length: 8 }, (_, index) => ({
    id: "other-" + index, workspace: "D:\\analysis", title: "Report", updated_at: 100 + index,
  }));
  sessions.push({ id: "old-own", workspace: "D:\\game", title: " ", updated_at: 1 });
  assert.deepEqual(developerProjectWork("D:\\game", groups, [], sessions).recent,
    [{ id: "old-own", workspace: "D:\\game", title: "新会话", updated_at: 1 }]);
});
