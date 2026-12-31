const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const {spawnSync}=require("node:child_process");
assert.equal(process.env.GITHUB_ACTIONS,"true");
assert.equal(process.env.RUNNER_ENVIRONMENT,"github-hosted");
const plugin=process.env.PLUGIN_ROOT;
const data=process.env.PLUGIN_DATA;
const hooks=JSON.parse(fs.readFileSync(path.join(plugin,"hooks.json"),"utf8"))["skill-dock-sync-reminder"];
const cmd=path.join(process.env.SystemRoot,"System32/cmd.exe");
for(const [event,bom] of [["SessionStart",false],["PreInvocation",false],["SessionStart",true],["PreInvocation",true]]) {
  const workspace=path.join(path.dirname(data),"测试 工程 "+event+" "+bom);
  fs.mkdirSync(workspace,{recursive:true});
  const command=hooks[event][0].command;
  assert.ok(command.toLowerCase().startsWith('"'+process.execPath.toLowerCase()+'" '),"Hook must invoke the selected Node executable");
  const payload=Buffer.from((bom?"\uFEFF":"")+JSON.stringify({workspacePaths:[workspace],hookEventName:event}),"utf8");
  const result=spawnSync(cmd,["/d","/s","/c",'"'+command+'"'],{
    input:payload,encoding:"utf8",timeout:10000,windowsVerbatimArguments:true,cwd:plugin
  });
  console.log(event,"bytes",payload.length,"BOM",bom,"cmd exit",result.status,"response",result.stdout?.trim(),result.stderr||"");
  if(result.error) throw result.error;
  assert.equal(result.status,0);
  assert.deepEqual(JSON.parse(result.stdout),{});
  const state=JSON.parse(fs.readFileSync(path.join(data,"active-workspace.json"),"utf8"));
  assert.equal(state.hookEvent,event);
  assert.equal(state.workspace,workspace);
  console.log("Verified",event,"in",state.workspace);
}
