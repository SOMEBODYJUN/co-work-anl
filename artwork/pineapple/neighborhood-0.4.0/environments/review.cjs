// Visual review only. Each capture loads a different synthetic save in an isolated
// Chromium context. Use the normal-input smoke suite for progression tests.
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const {once} = require('node:events');
const assert = require('node:assert/strict');
const {chromium} = require('playwright-core');
const root = path.resolve(__dirname,'../../../..');
const dist = path.resolve(process.argv[2] || path.join(root,'.state/remake-candidate/maodie/dist'));
const out = path.resolve(process.argv[3] || path.join(__dirname,'../../neighborhood-0.4.0-preview/art-review'));
const {legacyFixture} = require(path.join(root,'integrations/pineapple-neighborhood/scripts/neighborhood-smoke.cjs'));
const key = 'pineapple.world.v1';
const viewport = {width:1100,height:760};
const actor = (x,y,dir=4)=>({x,y,dir});
const cases = [
  ['home','W001', [3.7,2.75,2],[2.6,2.75], {leash:'hook',window:0}],
  ['furnished','W001', [4.7,3.17,6],[3.25,2.95], {leash:'hook',window:2,closet:true,water:4,food:3,bottle:5,bag:9,house:true,display:true,displayBook:true}],
  ['night','W001',[3.7,2.97,4],[1.2,4.63,2], {clock:8400,leash:'hook',window:2,lamp:2,rest:'nest',sleep:true}],
  ['seated','W001',[6.2,3.98,4],[1.2,4.63,2], {clock:8400,leash:'hook',window:2,lamp:2,rest:'nest',sleep:true,sit:'OBJ7.W001.sofa'}],
  ['umbrella','W001',[4.38,2.43,2],[3.1,2.69,0], {leash:'hook',coat:'worn',umbrella:'worn',closet:true}],
  ['post','W002', [4.87,5.3,0],[3.5,5.8], {mail:true,letter:'box'}],
  ['passage','W002', [21.7,6.08,2],[20.42,6.36], {slow:true}],
  ['arcade','W004',[9.29,5.67,2],[8.4,4.95],{}],
  ['seat','W004',[16.47,6.12,2],[15.45,6.0],{}],
  ['ginkgo','W005',[7.09,6.94,6],[5.8,6.39],{}],
  ['promenade','W005',[10.99,5.58,2],[12.42,5.56,6],{}],
  ['green','W005',[21.46,6.82,2],[22.26,6.62],{}],
  ['contest','W005',[18.2,6.92,2],[19.14,6.77], {round:1,dogX:2.9,catX:5.3,dogHp:100,catHp:100}],
  ['gateway','S6-001',[3.95,-1.4,0],[4.87,-1.75],{}],
  ['mesh','S6-001',[8.42,-2.3,6],[7.32,-2.16,2],{}],
  ['hard','S6-001',[8.69,9.48,0],[1,-1.05], {area:'hard',waiting:true}],
  ['soft','S6-001',[18.01,6.05,2],[19.63,6.31,6], {area:'soft',foam:{place:'ground',x:18.8,y:6.16,z:0,vx:0,vy:0,vz:0,spin:0}}],
  ['airlock','S6-001',[18.37,-1.08,0],[19.74,-1.11],{air:'outer'}],
  ['open','W001',[4.42,3.27,6],[3.13,3.16],{front:true,side:true,closet:true,coat:'rack',umbrella:'rack',drip:true,mat:1,water:2,bottle:7}],
  ['garden','W004',[18.71,20.06,6],[17.21,20.01],{}],
  ['corner','S6-001',[2.38,12.98,0],[1,-1.05],{area:'hard',waiting:true}],
  ['entrance','W002',[3,1.09,0],[2,1],{}],
  ['backgate','W004',[3,1.14,0],[2,1],{}],
  ['lane','W005',[17,1.34,0],[16,1],{}],
  ['doorhandle','W001',[2.663,1.74,4],[4.1,3.1,2],{leash:'hook'},'OBJ7.W001.front'],
  ['cabinet','W001',[4.24,1.53,3],[2.95,3.11,0],{leash:'hook'},'OBJ7.W001.closet'],
  ['outside','W002',[3,1.06,0],[3.67,1.06,2],{leash:'clipped',front:true},'OBJ7.W001.front']
];
// Use ordinary map and menu input for grip inspection. Capture renderer output
// on the contact tick, before the hand returns to its resting position.
async function onDoorContact(page,id){
  const world=page.locator('main.world[data-ready=true]');
  if(await world.getAttribute('data-target')!==id){
    await page.keyboard.press('m');
    await page.locator('button[data-go="'+id+'"]').click();
    await page.locator('main.world[data-target="'+id+'"][data-mode=walk]').waitFor();
  }
  await world.focus();
  await page.keyboard.press('x');
  await page.locator('button[data-do="open_close"]').click();
  const frame=await page.waitForFunction(()=>{
    const state=document.querySelector('main.world')?.dataset;
    if(state?.mode==='acting'&&state.contact==='true')return document.querySelector('canvas').toDataURL('image/png');
  },undefined,{timeout:8000});
  const src=await frame.jsonValue();
  await frame.dispose();
  assert(src.startsWith('data:image/png;base64,'));
  return Buffer.from(src.split(',')[1],'base64');
}
const mime = {'.css':'text/css','.html':'text/html','.js':'application/javascript','.png':'image/png','.svg':'image/svg+xml','.ogg':'audio/ogg','.wav':'audio/wav','.mp3':'audio/mpeg','.woff2':'font/woff2'};
const server = http.createServer((req,res)=>{
  const u = new URL(req.url,'http://localhost');
  const filename = path.resolve(dist,'.'+(u.pathname==='/'?'/index.html':u.pathname));
  if(!filename.startsWith(dist+path.sep)||!fs.existsSync(filename)||!fs.statSync(filename).isFile()){
    res.writeHead(404).end();
    return;
  }
  res.writeHead(200,{'Content-Type':mime[path.extname(filename)]||'application/octet-stream'});
  const stream=fs.createReadStream(filename);
  res.once('close',()=>stream.destroy());
  stream.pipe(res);
});
async function main(){
  assert(fs.existsSync(path.join(dist,'index.html')),'Build the web frontend before capturing compositions');
  fs.mkdirSync(out,{recursive:true});
  server.listen(0,'127.0.0.1');
  await once(server,'listening');
  const origin = 'http://127.0.0.1:'+server.address().port;
  const browser=await chromium.launch(process.env.CHROMIUM?{executablePath:process.env.CHROMIUM}:{});
  const contextFor=save=>browser.newContext({viewport,storageState:{cookies:[],origins:[{origin,localStorage:[{name:key,value:JSON.stringify(save)}]}]}});
  const open = async context=>{
    const page=await context.newPage();
    page.on('pageerror',e=>console.error(e.message));
    page.on('console',m=>{if(m.type()==='error')console.error(m.text().slice(0,240))});
    page.on('requestfailed',r=>console.error(r.url().slice(0,170),r.failure()?.errorText));
    await page.goto(origin+'/?window=world',{waitUntil:'domcontentloaded'});
    const main=page.locator('main.world[data-ready=true]');
    await page.locator('main.world[data-ready=true],main.world [role=alert]').first().waitFor({timeout:25000}).catch(async error=>{console.error(await page.locator('body').innerText({timeout:1500}));throw error;});
    if(!await main.count())throw Error(await page.locator('body').innerText());
    return page;
  };
  try{
    console.log('Loading game in Chromium',origin);
    const initial=await contextFor(legacyFixture());
    const page = await open(initial);
    console.log('Fresh profile ready');
    await page.getByRole('button',{name:'暂停',exact:true}).click();
    await page.getByRole('button',{name:'保存并回桌面',exact:true}).click();
    await page.waitForURL('**/?window=pet');
    const save=await page.evaluate(k=>JSON.parse(localStorage.getItem(k)),key);
    assert(save.neighborhood);
    await initial.close();
    for(const [name,scene,owner,dog,extra,contactId] of cases){
      if(process.argv.length>4&&!process.argv.slice(4).includes(name))continue;
      const fixture = structuredClone(save);
      Object.assign(fixture.neighborhood,{scene,clock:4,owner:actor(...owner),dog:actor(...dog),leash:'waist'},extra);
      const temporary=await contextFor(fixture);
      try{
        const p=await open(temporary);
        assert.equal(await p.locator('main.world').getAttribute('data-scene'),scene);
        await p.waitForTimeout(450);
        const image=contactId?await onDoorContact(p,contactId):await p.screenshot({type:'png'});
        const target=path.join(out,'composition-'+name+'.png');
        fs.writeFileSync(target+'.tmp',image);
        fs.renameSync(target+'.tmp',target);
        console.log('Composition',scene,name);
      }finally{await temporary.close();}
    }
  }finally{await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>server.close());
