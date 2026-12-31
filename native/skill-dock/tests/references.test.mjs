import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { SkillDockManager, parseSkillFrontmatter } from "../server/core.mjs";
import { SkillBM25Index } from "../server/bm25.mjs";
import { alias, available } from "../ui/src/task.js";
import { discover, origin } from "../server/discovery.mjs";
import lock from "../../../delivery/professional.json" with {type:"json"};

function fixture(t) {
  const base = fs.mkdtempSync(path.join(os.tmpdir(),"skill-dock-引用 "));
  t.after(() => fs.rmSync(base,{recursive:true,force:true}));
  const ws=path.join(base,"示例 项目"), privateRoot=path.join(base,"个人方法");
  const geminiRoot=path.join(base,".gemini"), config=path.join(geminiRoot,"config");
  const save=(file,x) => {
    fs.mkdirSync(path.dirname(file),{recursive:true});
    fs.writeFileSync(file,typeof x === "string" ? x : JSON.stringify(x));
  };
  const skill=(dir,name,extra="")=>{
    const file=path.join(dir,"SKILL.md");
    save(file,`---\nname: ${name}\ndescription: test\n${extra}\n---\n\n# Notes\n`);
    return file;
  };
  fs.mkdirSync(ws);
  const manager=new SkillDockManager({geminiRoot,dataDir:path.join(base,"data"),initialWorkspace:ws});
  manager.settings.libraries=[];
  return {ws,privateRoot,config,manager,save,skill};
}

test("external Skills use include_only, inherit filters, BOM and global exclusions without making mutable copies",t=>{
  const {ws,privateRoot,config,manager,save,skill}=fixture(t);
  const selected=skill(path.join(privateRoot,"nested","one"),"test-one");
  const old=fs.readFileSync(selected,"utf8");
  skill(path.join(privateRoot,"two"),"test-two");
  skill(path.join(privateRoot,"nested","other"),"unlisted");
  skill(path.join(config,"skills","exclude-me"),"exclude-me");
  const parent=path.join(privateRoot,".agents","skills.json");
  save(parent, {entries:[{path:".",include_only:["nested/one","two"]}]});
  save(path.join(config,"skills.json"),"\uFEFF"+JSON.stringify({
    inherits:[{path:parent,exclude:["test-two"]}],
    entries:[{path:selected},{path:privateRoot,include_only:["../bad"]}],
    exclude:["exclude-me"]
  }));
  const state=manager.getFullState({workspace:ws});
  assert.deepEqual(state.globalSkills.map((s)=>s.name),["test-one"]);
  assert.ok(state.globalSkills[0].readOnly && !state.globalSkills[0].canToggle);
  assert.equal(state.activeSkills.length,0);
  assert.equal(state.summary.libraryTotalSkills,0);
  assert.throws(()=>manager.toggleItem({scope:"global",sourceKind:"skills-json",kind:"skill",itemPath:path.dirname(selected),enable:false}));
  assert.equal(fs.readFileSync(selected,"utf8"),old);
  assert.ok(!fs.existsSync(path.join(ws,".agents/skills")));
});

test("project references resolve at workspace root and cannot index an outside private directory",t=>{
  const {ws,privateRoot,manager,save,skill}=fixture(t);
  skill(privateRoot,"private");
  skill(path.join(ws,"refs","nested","one"),"one");
  skill(path.join(ws,"refs","extra"),"extra");
  const file=path.join(ws,".agents","skills.json");
  save(file, {entries:[{path:"refs",include_only:["nested/one"]},{path:privateRoot}],inherits:[{path:file}]});
  assert.deepEqual(discover(file,"skill",parseSkillFrontmatter,ws).found.map((s)=>s.name),["one"]);
  const state=manager.getFullState({workspace:ws});
  assert.deepEqual(state.activeSkills.map((s)=>s.name),["one"]);
  assert.equal(state.activeSkills[0].canToggle,false);
});

test("manifest plugin children preserve real names, disabled status and read-only MCP metadata",t=>{
  const {ws,privateRoot,config,manager,save,skill}=fixture(t);
  const group=path.join(privateRoot,"demo");
  save(path.join(group,"plugin.json"),{name:"demo",displayName:"Example"});
  save(path.join(group,"mcp_config.json"),{mcpServers:{sample:{command:"test",env:{API_KEY:"private-value"}}}});
  skill(path.join(group,"skills","do-work"),"do-work");
  save(path.join(config,"plugins.json"),{entries:[{path:privateRoot,include_only:["demo"]}]});
  save(path.join(config,"config.json"),{plugins:{demo:{enabled:false}}});
  const state=manager.getFullState({workspace:ws});
  assert.deepEqual(state.globalSkills.map(s=>[s.name,s.enabled,s.canToggle]),[["do-work",false,false]]);
  assert.deepEqual(state.globalMcps.map(s=>[s.name,s.enabled,s.canToggle]),[["sample",false,false]]);
  assert.doesNotMatch(JSON.stringify(state.globalMcps),/private-value/);
});

test("slash composition rejects stale, duplicate, disabled, reserved and malformed names across scopes",t=>{
  const {ws,privateRoot,config,manager,save,skill}=fixture(t);
  skill(path.join(ws,".agents/skills/twin"),"twin");
  skill(path.join(privateRoot,"duplicate"),"twin");
  skill(path.join(privateRoot,"blocked"),"blocked","disable-slash-command: true");
  skill(path.join(privateRoot,"manual"),"manual","disable-model-invocation: true");
  skill(path.join(privateRoot,"unsafe"),"run-me /other");
  skill(path.join(privateRoot,"mcp"),"mcp");
  save(path.join(config,"skills.json"),{entries:[{path:privateRoot}]});
  const {activeSkills,globalSkills}=manager.getFullState({workspace:ws});
  const all=[...activeSkills,...globalSkills], disabled=available(all);
  assert.equal(all.length,6);
  for(const s of all) {
    assert.equal(disabled.get(s.skillMdPath)==="",s.name==="manual");
    if(s.name==="twin")assert.equal(disabled.get(s.skillMdPath),"同名冲突");
  }
  assert.equal(available([{...all[0],enabled:false}]).get(all[0].skillMdPath),"已停用");
});

test("all selected names have Chinese aliases, Chinese library search works and changed copies do not claim a verified source",t=>{
  const {privateRoot,skill}=fixture(t);
  for(const source of lock.sources)for(const s of source.skills.filter((x)=>x.selected)) {
    assert.match(alias(s.name)[0],/\p{Script=Han}/u,s.name);
  }
  const index = new SkillBM25Index([{name:"obsidian-cli",description:"English description",libraryName:"Example"}]);
  assert.ok(index.search("检索").length);
  const file=skill(path.join(privateRoot,"upstream","goal-skills"),"goal-skills");
  assert.equal(origin(file).verified,false);
  assert.equal(origin(skill(path.join(privateRoot,"other"),"goal-skills")),null);
});
