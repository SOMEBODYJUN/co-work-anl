import assert from "node:assert/strict";
import test from "node:test";
import { matching, filePath, reference, registryCommand } from "../integrations/shared/cards.mjs";

const root = "D:\\我的 AI\\workstation";
const action = {id:"lookup",label:"查找",description:"主题检索",prompt:"按我的原话检索并列出来源。",command:["never","run"]};
const card = {id:"pp-papers",name:"论文库",description:"研究资料",type:"skill",category:"科研",
  path:"skills/pp-papers",tags:["Paper"],actions:[action]};

test("交叉检索类型、用途、中文子动作和标签", () => {
  assert.deepEqual(matching([card], "检索 PAPER", "skill", "科研"), [card]);
  assert.deepEqual(matching([card], "检索", "mcp", "科研"), []);
  assert.deepEqual(matching([card], "", "", "生活"), []);
});
test("拖出的引用保留原话与路径，不执行命令", () => {
  const text = reference(root, card, action);
  assert.ok(text.includes("[pp-papers/lookup]"));
  assert.ok(text.endsWith(action.prompt));
  assert.ok(text.includes(root+"\\skills\\pp-papers"));
  assert.ok(!text.includes("never"));
  assert.equal(filePath("/a b","skills/pp-papers"), "/a b/skills/pp-papers");
});
test("PowerShell 输出仅支持指定操作，路径被单引号保护", () => {
  const path = "D:\\O'Brien\\a; $x.json";
  assert.equal(registryCommand(root, "replace", path),
    "python '"+root+"\\scripts\\registry.py' register 'D:\\O''Brien\\a; $x.json' --replace");
  assert.throws(() => registryCommand(root, "replace", "x\ny"));
  assert.throws(() => registryCommand(root, "replace", "C:\\x\u2019x"));
  assert.throws(() => registryCommand(root, "delete", path));
});
