// Original animation art is in sources. A cell denotes a crop in that original image,
// in source pixels. Anchor coordinates authored below are local to the visible crop.
// A single metre scale is chosen by anatomy for each animation strip, never by box fit.
const {sheet,hash}=require('./sheets.cjs')
const fs=require('node:fs')
const path=require('node:path')
const assert=require('node:assert/strict')
const {PNG}=require('pngjs')
const runtime=path.resolve(__dirname,'../../../../integrations/pineapple-neighborhood/assets')
const target=process.argv.includes('--runtime')?runtime:path.join(__dirname,'generated')
const frames={},clips={},sheets={},contacts={},origins={}
fs.mkdirSync(target,{recursive:true})
function writeAtomic(file,data){
  const partial=file+'.'+process.pid+'.tmp'
  try{
    fs.writeFileSync(partial,data)
    fs.renameSync(partial,file)
  }finally{
    if(fs.existsSync(partial))fs.unlinkSync(partial)
  }
}
function load(name,cols=4,rows=4){
  const {cells,png,source,sourceSha256,alphaAudit}=sheet(name,cols,rows)
  const file=cells[0].file
  const bytes=PNG.sync.write(png)
  writeAtomic(path.join(target,file),bytes)
  sheets[file]={width:png.width,height:png.height,sha256:hash(bytes),source,sourceSha256,alphaAudit,count:0}
  return (n,id,dir,scale,joints)=>{
    // A separate model edit fixes the near ear in the north-west view.
    // On that sheet the stride, passing and idle rows share a single heading.
    if(dir==='NW'&&nwSource[name]!==undefined){
      assert(n>=9&&n<=12)
      return northwest(n-8+nwSource[name]*4,id,dir,scale,joints)
    }
    const c=cells[n-1]
    origins[id]=n
    assert(c&&!frames[id],id)
    const ax=Math.round(c.w/2),ay=c.h
    frames[id]={...c,dir,ax,ay,worldScale:+scale.toFixed(9),...joints}
    sheets[file].count++
    return id
  }
}
function clip(key,ids,ms,loop=false,contactIndex,anchor,toolAlreadyIncluded=false){
  const times=Array.isArray(ms)?ms:ids.map(()=>ms)
  assert(ids.length&&ids.length===times.length&&ids.every(i=>frames[i]),key+' '+ids)
  clips[key]={frames:ids,ms:times,loop}
  if(contactIndex!==undefined){
    assert(frames[ids[contactIndex]][anchor],key+' '+anchor)
    contacts[key]={contactMs:times.slice(0,contactIndex).reduce((a,b)=>a+b,0),anchor,toolAlreadyIncluded}
  }
}
function action(key,dir,...a){
  clip(key+'.'+dir,...a)
  if(dir==='E'||dir==='S'&&!clips[key])clip(key,...a)
}
const cardinal=['S','E','N','W'],diagonal=['SE','NE','NW','SW']
function walk(who,d,ids){
  const [idle,long,pass,other]=ids
  const key=n=>who+'.'+n+'.'+d
  const stride=who==='dog'?115:who==='cat'?102:148
  clip(key('idle'),[idle],1000,true)
  clip(key('start'),[idle,pass,long],[50,78,80])
  clip(key('walk'),[long,pass,other,idle],[stride,stride-10,stride,stride-10],true)
  clip(key('stop'),[pass,idle],[100,145])
  clip(key('turn'),[pass,idle],[72,86])
  clip(key('run'),[long,pass,other,idle],Math.round(stride*.60),true)
}
function dog(dir,ax,by,rx,ry,hx,hy,nx,ny,px,py,extra={}){
  const ear=dir.endsWith('E')?'black':dir.endsWith('W')?'spotted':dir==='S'?'black-left':'black-right'
  return {ax,body:[ax,by],ring:[rx,ry],head:[hx,hy],nose:[nx,ny],paw:[px,py],ear,...extra}
}
function person(ax,hx,hy,bx,by,tx,ty,extra={}){
  return {ax,hand:[hx,hy],body:[bx,by],head:[tx,ty],...extra}
}
const nwSource={'dog-diag':0,'dog-diag-step':1,'dog-idle-diag':2}
const northwest=load('dog-nw')
const dogWalk={
  S:[[62,132,62,108,59,3,61,55,77,225],[59,132,59,108,59,3,60,55,51,225],[60,132,61,108,60,3,61,55,52,225],[59,132,59,108,59,3,61,55,71,225]],
  E:[[122,100,194,96,194,2,249,36,160,197],[122,100,197,96,198,2,259,36,215,195],[122,100,192,96,191,2,254,36,149,197],[122,100,200,96,199,2,257,36,220,194]],
  N:[[51,124,52,63,52,3,51,30,49,180],[51,124,52,63,52,3,51,30,68,197],[53,124,52,63,52,3,51,30,38,184],[53,124,52,63,52,3,51,30,67,197]],
  W:[[140,102,64,95,64,3,6,36,77,196],[140,102,65,95,65,3,6,36,34,195],[140,102,68,95,65,3,6,36,71,195],[140,102,68,95,65,3,6,36,38,196]],
  SE:[[100,102,150,99,151,3,184,56,124,189],[110,102,170,99,175,3,207,56,184,188],[102,102,157,101,162,3,195,58,127,172],[104,102,160,99,166,3,201,56,178,188]],
  NE:[[108,108,161,88,158,3,205,25,143,195],[116,108,179,88,171,3,218,25,179,195],[100,108,152,88,151,3,201,25,130,187],[96,108,155,88,152,3,197,25,174,167]],
  NW:[[99,108,36,85,41,3,5,27,55,189],[113,108,42,85,47,3,5,27,23,188],[109,108,43,85,45,3,5,27,69,189],[107,108,38,85,44,3,5,27,30,189]],
  SW:[[113,109,51,98,57,4,15,60,80,186],[119,106,62,95,66,4,18,60,37,184],[124,106,61,95,63,4,19,60,74,172],[123,106,62,95,66,4,18,60,42,184]]
}
const ownerWalk={
  S:[[57,94,160],[57,100,151],[57,95,151],[57,92,151]],
  E:[[55,40,160],[54,20,150],[52,26,150],[54,84,140]],
  N:[[54,18,155],[53,18,142],[53,18,142],[54,18,142]],
  W:[[55,65,159],[62,93,147],[53,89,145],[61,95,145]],
  SE:[[55,30,161],[63,16,150],[55,22,155],[57,19,150]],
  NE:[[54,84,155],[55,102,131],[54,92,136],[56,93,136]],
  NW:[[52,21,153],[65,16,128],[56,18,131],[65,17,128]],
  SW:[[56,79,155],[58,97,144],[54,87,133],[60,98,144]]
}
for(const [kind,dirs] of [['card',cardinal],['diag',diagonal]]){
  const man=load('owner-'+kind),pup=load('dog-'+kind)
  for(const [r,d] of dirs.entries()){
    const f=ownerWalk[d].map(([ax,x,y],i)=>man(4*r+i+1,'owner.'+d+'.'+i,d,1.75/222,person(ax,x,y,ax,122,ax,10)))
    walk('owner',d,f)
    const g=dogWalk[d].map((points,i)=>pup(4*r+i+1,'dog.'+d+'.'+i,d,1/202,dog(d,...points)))
    walk('dog',d,g)
  }
}
function emit(){
  writeAtomic(path.join(__dirname,'manifest.json'),JSON.stringify({frames,clips,sheets,contacts},null,2)+'\n')
  console.log(Object.keys(frames).length+' poses / '+Object.keys(clips).length+' clips / '+Object.keys(sheets).length+' sources.')
}
// [foot centre x, rib y, ring x/y, crown x/y, nose x/y, active paw x/y].
// The tip of the tongue extends below the feet, never change the foot plane for it.
const daily=load('daily')
const care=load('care')
const run=load('dog-run')
const dailyJ=[
  [99,133,141,104,128,3,181,35,121,218],[111,130,168,105,162,3,221,35,188,181],
  [131,114,202,104,192,4,256,34,241,158],[103,54,115,64,157,16,189,90,144,93],
  [92,133,52,104,58,3,8,35,70,218],[118,130,64,105,62,3,8,35,45,181],
  [144,114,73,104,77,4,15,34,30,158],[112,54,101,65,68,16,27,93,68,93],
  [109,54,125,64,166,16,197,91,156,93],[129,66,208,85,223,4,274,34,207,105],
  [135,115,217,102,213,4,272,36,226,169],[144,133,191,171,208,87,264,118,254,195],
  [118,54,100,66,60,15,29,94,63,93],[150,66,76,85,66,4,7,35,83,105],
  [148,115,67,102,62,4,7,36,43,169],[151,133,101,171,79,93,28,123,43,204]
]
const careJ=[
  [128,98,199,94,204,3,258,32,161,200],[120,45,180,66,226,29,248,103,150,140],
  [118,46,171,85,218,61,245,131,147,135,{ay:144,tongue:[232,147]}],
  [116,46,164,87,208,68,232,141,145,135,{ay:144,tongue:[216,153]}],
  [144,98,71,95,63,3,8,33,107,202],[145,42,86,68,44,27,7,98,121,140],
  [147,42,85,79,32,49,7,120,112,134,{ay:143,tongue:[21,137]}],
  [145,42,84,85,30,60,10,136,107,134,{ay:143,tongue:[24,151]}],
  [127,112,188,95,178,3,219,7,161,208],[126,112,187,96,180,3,226,13,160,208],
  [125,104,185,90,184,4,229,25,201,148],[126,102,184,87,190,4,228,29,260,97],
  [120,110,47,93,55,3,7,12,85,204],[125,110,54,93,58,3,7,15,91,203],
  [122,102,55,90,55,3,7,29,31,147],[159,102,96,88,91,3,43,31,13,106]
]
const runJ=[
  [156,95,242,91,246,3,308,36,299,143,{ay:199}],[163,87,225,95,247,3,294,38,150,181],
  [156,84,191,94,212,3,258,36,123,158,{ay:190}],[129,98,206,87,205,3,264,34,241,138],
  [160,94,84,85,83,3,26,33,35,142,{ay:193}],[126,91,71,91,66,3,7,34,65,179],
  [110,86,69,93,57,3,8,37,113,153,{ay:190}],[147,99,71,84,60,3,11,34,28,143],
  [124,100,190,94,192,3,249,35,158,197],[120,88,170,89,179,3,233,30,133,178],
  [111,105,182,100,183,3,231,9,144,202],[118,113,172,148,189,62,239,97,185,171],
  [124,99,67,94,64,3,7,36,90,199],[120,87,65,87,62,3,7,34,94,179],
  [124,105,59,100,60,3,7,10,90,200],[136,111,80,146,70,67,9,100,40,172]
]
for(const d of ['E','W']){
  const id='dog.'+d+'.0', delta=d==='E'?0:4
  const insert=(source,joints,family,px)=>Array.from({length:8},(_,j)=>{
    const i=j%4+delta+(j>=4?8:0)
    return source(i+1,'dog.'+family+'.'+(i+1),d,1/px,dog(d,...joints[i]))
  })
  const [sit,bend,down,curl,nap,head,lift,bow]=insert(daily,dailyJ,'pose',228)
  const [look,sniff,lap,sip,up,close,raise,reach]=insert(care,careJ,'care',210)
  const [fly,land,tuck,leap,pee,squat,bark,pounce]=insert(run,runJ,'motion',205)
  const act=(name,...args)=>action('dog.'+name,d,...args)
  act('sit',[id,bend,sit],[82,104,570],false,2,'body')
  act('lie',[sit,bend,lift,down,head],[120,130,140,220,600],false,3,'body')
  act('sleep',[head,curl,nap],[240,360,1700],false,1,'body')
  act('wake',[nap,head,down,lift,bow,id],[155,215,220,178,300,100])
  act('stretch',[head,lift,bow,id],[114,164,412,135])
  act('stand',[sit,bend,id],[120,132,181])
  act('sniff',[id,look,sniff,lap,sniff,look,id],[72,105,196,132,296,128,107],false,2,'nose')
  act('drink',[id,look,sniff,lap,sip,lap,sip,lap,sniff,look,id],[91,113,110,115,118,136,125,160,119,113,93],false,3,'tongue')
  act('eat',[id,look,sniff,lap,sniff,lap,sniff,look,id],[94,135,134,143,110,114,151,126,117],false,2,'nose')
  act('bark',[id,look,up,bark,up,look,id],[75,65,72,165,93,120,108],false,3,'nose')
  act('paw',[id,look,raise,reach,raise,look,id],[103,133,154,596,143,121,98],false,3,'paw')
  act('shake',[id,look,raise,reach,raise,reach,raise,look,id],[103,133,154,186,125,208,130,115,107],false,3,'paw')
  act('pee',[id,look,pee,look,id],[120,117,696,125,142],false,2,'body')
  act('poop',[id,sniff,squat,look,id],[110,160,780,130,140],false,2,'body')
  act('chin',[id,look,up,close,up,look,id],[180,210,194,176,155,181,198],false,2,'ring')
  act('run',[leap,fly,land,tuck],[84,78,74,66],true)
  act('attack',[id,pounce,leap,fly,land,look,id],[90,151,90,115,89,148,125],false,3,'nose')
  act('dodge',[id,look,tuck,leap,land,id],[85,85,110,85,120,133],false,3,'body')
}
require('./steps.cjs')({load,clip,person,dog,dogWalk,cardinal,diagonal})
require('./household.cjs')({load,action,person})
require('./visitors.cjs')({load,cardinal,diagonal,walk,action,person,frames,sheets,clip})
require('./idle.cjs')({load,cardinal,diagonal,dog,clip})
require('./costumes.cjs')({load,target,frames,origins})
require('./handle.cjs')({load,action,person})
require('./front-back.cjs')({load,action,person})
emit()
