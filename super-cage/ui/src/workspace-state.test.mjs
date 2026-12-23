import test from "node:test";
import assert from "node:assert/strict";
import { projectGroups, projectName, projectTabContext, tabName, tabMatches } from "./workspace-state.mjs";

test("duplicate folders use the shortest distinctive parent without changing project identities", () => {
  const projects = ["C:\\game\\work\\demo", "D:\\game\\work\\demo", "D:\\analysis\\demo", "/repo/unique"];
  const groups = projectGroups({ projects });
  assert.deepEqual(groups.map(g => g.workspace), projects);
  assert.deepEqual(groups.map(g => g.name), ["demo", "demo", "demo", "unique"]);
  assert.deepEqual(projects.map(p => projectName(p, groups)),
    ["demo · C:/game/work", "demo · D:/game/work", "demo · analysis", "unique"]);
});

test("editor labels, custom names and searches distinguish two folders called 报价", () => {
  const groups = projectGroups({ project_groups: [
    { workspace: "C:\\沪\\报价", name: "上海", folders: ["C:\\沪\\报价", "C:\\附件"] },
    { workspace: "C:\\粤\\报价", name: "广州", folders: ["C:\\粤\\报价"] },
  ] });
  const tabs = groups.map(({workspace}, id) => ({ id, kind: "editor", workspace, ...projectTabContext(workspace, groups) }));
  const saved = { 0: { title: "上周结果" } };
  assert.deepEqual(tabs.map(tab => tabName(tab, saved)), ["上周结果", "文件 · 广州"]);
  assert.equal(projectTabContext("C:\\附件", groups).projectLabel, "上海 / 附件");
  for (const [query, expected] of [["上周", [0]], ["上海", [0]], ["沪", [0]], ["广州", [1]], ["报价", [0, 1]]])
    assert.deepEqual(tabs.filter(tab => tabMatches(tab, saved, query)).map(tab => tab.id), expected);
});

test("client shares never expose their mount IDs in project labels", () => {
  const projects = ["a","b"].map(c => "/run/cage-client-projects/" + c.repeat(32));
  const groups = projectGroups({ projects });
  assert.equal(new Set(projects.map(path => projectName(path, groups))).size, 2);
  for (const path of projects) assert.ok(!JSON.stringify(projectTabContext(path, groups)).includes(path.slice(-32)));
});
