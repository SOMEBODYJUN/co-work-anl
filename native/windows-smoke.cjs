// Inspect only the real Tauri WebView on an ephemeral Windows runner.
// Connect to its page target directly. A WebView2 host does not always
// provide the browser process target expected by browser-level automation.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const sleep = ms => new Promise(resolve => setTimeout(resolve,ms));
const json = s => JSON.parse(s);
async function connect(url) {
  const socket = new WebSocket(url);
  let n=0;
  const requests = new Map();
  socket.addEventListener("message", e => {
    const item = json(e.data);
    if (item.method==="Runtime.exceptionThrown") console.error("WebView exception",item.params.exceptionDetails.text);
    if (!requests.has(item.id)) return;
    const { resolve,reject,timer }=requests.get(item.id);
    requests.delete(item.id);clearTimeout(timer);
    if (item.error) reject(Error(item.error.message)); else resolve(item.result);
  });
  await new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>reject(Error("WebView socket timeout")),6000);
    socket.onopen=()=>{clearTimeout(timer);resolve()};
    socket.onerror=()=>{clearTimeout(timer);reject(Error("WebView socket unavailable"))};
  });
  function send(method,params={}) {
    return new Promise((resolve,reject)=>{
      const id=++n;
      const timer=setTimeout(()=>{requests.delete(id);reject(Error(method+" timed out"))},12000);
      requests.set(id,{resolve,reject,timer});
      socket.send(JSON.stringify({id,method,params}));
    });
  }
  return {send,close:()=>socket.close()};
}
(async()=>{
  assert.equal(process.env.GITHUB_ACTIONS,"true");
  assert.equal(process.env.RUNNER_ENVIRONMENT,"github-hosted");
  const origin="http://127.0.0.1:9394";
  let target,last;
  for (let i=0; i<75; i++) {
    try {
      const response=await fetch(origin+"/json/list",{signal:AbortSignal.timeout(1300)});
      const targets=await response.json();
      last=targets.map(t=>({type:t.type,url:t.url.split("?")[0].slice(0,100)}));
      target=targets.find(t=>t.type==="page" && /^(https?:\/\/tauri\.localhost|tauri:\/\/localhost)\//.test(t.url));
      if (target) break;
    } catch(e) {last=e.cause?.code || e.message}
    if (i%12===0) console.log("Waiting for native WebView",last);
    await sleep(500);
  }
  if(!target) throw Error("Native Tauri page was not published: "+JSON.stringify(last));
  console.log("Real WebView2 target",target.type,target.url.split("?")[0]);
  const ws=new URL(target.webSocketDebuggerUrl);
  assert.ok(["localhost","127.0.0.1"].includes(ws.hostname)&&ws.port==="9394"&&ws.protocol==="ws:");
  const {send,close}=await connect(ws.href);
  async function evaluate(expression) {
    const value=await send("Runtime.evaluate",{expression,returnByValue:true});
    if (value.exceptionDetails) throw Error(value.exceptionDetails.text);
    return value.result.value;
  }
  async function snapshot(file) {
    const {data}=await send("Page.captureScreenshot",{format:"png"});
    fs.writeFileSync("smoke/"+file+".png",Buffer.from(data,"base64"));
  }
  try {
    await send("Runtime.enable");
    let point;
    for(let i=0;i<55&&!point;i++) {
      point=await evaluate(`(() => {
        const el=document.querySelector('button[aria-label="打开 Gopeed"]');
        if (!el || el.disabled) return null;
        el.scrollIntoView({block:"center"});
        const r=el.getBoundingClientRect();
        const x=r.left+r.width*.5,y=r.top+r.height*.5;
        return el.contains(document.elementFromPoint(x,y)) ? {x,y} : null;
      })()`);
      if(!point)await sleep(350);
    }
    await snapshot("harnesskit");
    if(!point)throw Error("Gopeed unavailable: "+await evaluate("document.body.innerText.slice(0,500)"));
    await send("Input.dispatchMouseEvent",{type:"mouseMoved",...point});
    await send("Input.dispatchMouseEvent",{type:"mousePressed",...point,button:"left",buttons:1,clickCount:1});
    await send("Input.dispatchMouseEvent",{type:"mouseReleased",...point,button:"left",buttons:0,clickCount:1});
    await sleep(1200);await snapshot("after-click");
    console.log("Pointer clicked visible Gopeed row",point);
    // Exercise the desktop-only manifest bridge, native filter and preview
    // with an externally installed method, not an in-project copy.
    async function clickVisible(selector) {
      let p;
      for(let i=0;i<40&&!p;i++) {
        p=await evaluate(`(() => {
          const el=document.querySelector(${JSON.stringify(selector)});
          if(!el) return null;
          el.scrollIntoView({block:"center"});
          const r=el.getBoundingClientRect();
          const x=r.left+r.width/2,y=r.top+r.height/2;
          return el.contains(document.elementFromPoint(x,y)) ? {x,y} : null;
        })()`);
        if(!p)await sleep(200);
      }
      assert.ok(p,"Missing visible "+selector);
      await send("Input.dispatchMouseEvent",{type:"mouseMoved",...p});
      await send("Input.dispatchMouseEvent",{type:"mousePressed",...p,button:"left",buttons:1,clickCount:1});
      await send("Input.dispatchMouseEvent",{type:"mouseReleased",...p,button:"left",buttons:0,clickCount:1});
      await sleep(300);
    }
    try {
      await clickVisible('input[placeholder="搜索名称或用途"]');
      await send("Input.insertText",{text:"调查"});
      await sleep(400);
      assert.equal(await evaluate('document.querySelector(\'input[placeholder="搜索名称或用途"]\').value'),"调查");
      await clickVisible('button[aria-label="查看 comprehensive-search"]');
      await clickVisible('button[aria-label="预览原文 comprehensive-search"]');
      let raw;
      for (let i=0;i<40&&!raw;i++) {
        raw=await evaluate('document.querySelector(\'pre[aria-label="技能原文"]\')?.textContent');
        if(!raw)await sleep(200);
      }
      assert.ok(raw,"Desktop skill preview did not load");
      const hash=require("node:crypto").createHash("sha256").update(raw).digest("hex");
      assert.equal(hash,process.env.EXPECTED_SKILL_DIGEST.toLowerCase());
      console.log("Verified desktop inherited Skill discovery, Chinese search and exact source preview",hash);
    } finally { await snapshot("skill-reference") }

  } finally { close() }
})().catch(err=>{console.error(err);process.exit(1)});
