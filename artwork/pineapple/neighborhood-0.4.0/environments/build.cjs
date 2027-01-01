// Art indexing only. The PNGs came from the image model. This program never
// paints, rescales, quantizes, composites or rewrites the transparent sheets.
// --convert copies original RGB samples into RGBA with a solid alpha channel.
const fs = require('node:fs');
const path = require('node:path');
const { PNG } = require('pngjs');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
process.chdir(__dirname);
const runtime = path.resolve(__dirname, '../../../../integrations/pineapple-neighborhood/assets');
const frames = {}, scenes = {}, sheets = {}, images = {}, aliases = {}, bases = {};
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
// Local shorthand is expanded to the original catalog keys in the manifest.
function publish(file, bytes) {
  const staging = file + '.' + process.pid + '.tmp';
  try {
    fs.writeFileSync(staging,bytes,{flag:'wx'});
    if (file.endsWith('.json')) JSON.parse(fs.readFileSync(staging,'utf8'));
    fs.renameSync(staging,file);
  } finally {
    fs.rmSync(staging,{force:true});
  }
}
const id=(s)=>s.replace(/^h\./,'OBJ7.W001.').replace(/^d\./,'SLOT7.W001.').replace(/^m\./,'OBJ7.W002.').replace(/^c\./,'OBJ7.W004.').replace(/^p\./,'OBJ7.W005.').replace(/^b\./,'OBJ7.S6-001.');
const round=n=>Math.round(n*1e7)/1e7;
function sheet(file){
  if(!images[file]){
    const scene = file.startsWith('scene-');
    const source = scene ? 'originals/' + file : file;
    const original = fs.readFileSync(source);
    const decoded = PNG.sync.read(original);
    if (scene && process.argv.includes('--convert')) {
      assert.equal(original[24], 8, source);
      assert.equal(original[25], 2, source);
      const rgba = PNG.sync.write(decoded, {colorType: 6, bitDepth: 8});
      assert(decoded.data.equals(PNG.sync.read(rgba).data), file);
      publish(file, rgba);
    }
    const bytes = scene ? fs.readFileSync(file) : original;
    assert.equal(bytes[24], 8, file);
    assert.equal(bytes[25], 6, file);
    const p = images[file] = scene ? PNG.sync.read(bytes) : decoded;
    assert.equal(p.width, decoded.width, file);
    assert.equal(p.height, decoded.height, file);
    assert(p.data.equals(decoded.data), file);
    sheets[file] = {
      width: p.width, height: p.height, sha256: digest(bytes),
      source, sourceSha256: digest(original),
      conversion: scene ? 'RGB8 to RGBA8, opaque' : 'none'
    };
  }
  return images[file];
}
function scene(sceneId,key,[x0,y0,x1,y1],[l,b,r,t],backdrop,overlays){
  const file='scene-'+key+'.png',{width:w,height:h}=sheet(file),mx=(r-l)/(x1-x0),my=(t-b)/(y1-y0);
  const worldBounds=[l-x0*mx,b-(h-y1)*my,r+(w-x1)*mx,t+y0*my].map(round);
  scenes[sceneId]=[{file,layer:'background',worldBounds,floorRect:[x0,y0,x1,y1],floorBounds:[l,b,r,t]}];
  bases[sceneId]={backdrop,overlays,floorRect:[x0,y0,x1,y1],floorBounds:[l,b,r,t]};
}
function slice(src,x,y,w,h){
  const out={file:src.file,x:src.x+x,y:src.y+y,w,h,ax:src.ax-x,ay:src.ay-y,worldScale:src.worldScale};return out;
}
function split(name,depth){
  const f=frames[name],h=Math.round(depth*f.h);if(h<=0||h>=f.h)throw Error(name+'/'+h+' '+f.h);
  frames[name+'.back']=slice(f,0,0,f.w,h);frames[name+'.front']=slice(f,0,h,f.w,f.h-h);
}
// Find the illustrated contents inside each authored cell. Alpha is measured
// for the crop only. Three source pixels of edge padding remain untouched.
function add(group,names,settings,cols=4,rows=4,boxes){
  const file='prop-'+group+'.png',img=sheet(file),{width:W,height:H,data}=img;
  const rb=Array(rows+1).fill().map((_,i)=>Math.round(i*H/rows)),cb=Array(cols+1).fill().map((_,i)=>Math.round(i*W/cols));
  let ii=0;
  const cells=names.trim().split(/\s+/);
  assert.equal(cells.length,cols*rows,file);
  for(const rawKey of cells){
    const key=id(rawKey),col=ii%cols,row=Math.floor(ii/cols),[L,T,R,B]=boxes?.[ii]||[cb[col],rb[row],cb[col+1],rb[row+1]];
    ++ii;if(key==='-')continue;
    let x0=W,x1=0,y0=H,y1=0,cut=0;
    for(let v=T;v<B;v++)for(let u=L;u<R;u++){
      if(data[(v*W+u)*4+3]<8)continue;
      x0=Math.min(x0,u);x1=Math.max(x1,u);y0=Math.min(y0,v);y1=Math.max(y1,v);
      if(u===L||u===R-1||v===T||v===B-1)cut++;
    }
    assert.equal(cut,0,'Illustration touches a cell boundary: '+key);
    const x=Math.max(L,x0-3),y=Math.max(T,y0-3),w=Math.min(R,x1+4)-x,h=Math.min(B,y1+4)-y;
    let info=settings[rawKey],par=rawKey;while(!info&&par.includes('.')){par=par.slice(0,par.lastIndexOf('.')); info=settings[par];}
    if(!info||w<=0||h<=0||frames[key])throw Error('Frame '+key);
    const {scale,mw,mh,anchor=[.5,1],offset,depth,contact,kind}=info;
    const f=frames[key]={file,x,y,w,h,ax:Math.round(anchor[0]*w),ay:Math.round(anchor[1]*h),worldScale:round(scale??(mw?mw/w:mh/h))};
    if(!f.worldScale||!Number.isFinite(f.worldScale))throw Error(key+' scale');
    if(offset)f.offset=offset;
    if(kind)f.kind=kind;
    for(const [k,[x,y]] of Object.entries(contact||{}))f[k]=[Math.round(w*x),Math.round(h*y)];
    if(depth)split(key,depth);
  }
}
function alias(source,other){
  const from=id(source),to=id(other);if(!frames[from]||frames[to])throw Error(from+' or '+to);
  for(const suf of ['', '.back','.front'])if(frames[from+suf])frames[to+suf]={...frames[from+suf]};
  aliases[to]=from;
}
function write(){
  for(const [name,f] of Object.entries(frames)){
    const {width,height}=sheets[f.file];if(f.x<0||f.y<0||f.x+f.w>width||f.y+f.h>height)throw Error(name+' oob');
  }
  const active = new Set(Object.values(frames).map(f=>f.file));
  for(const plates of Object.values(scenes)) for(const plate of plates) active.add(plate.file);
  assert.deepEqual([...active].sort(), Object.keys(sheets).sort());
  const index = JSON.stringify({version:'0.4.0',projection:{x:1,y:.74,unit:'m',floorRect:'left,top,right,bottom',worldBounds:'left,bottom,right,top',offset:'world metres added to the object origin before projection',anchor:'source pixels relative to crop, measured from top left',layers:'Back and front crops preserve the same pivot as the complete frame. Each crop is sampled directly from the original PNG.'},scenes,frames,sheets,bases,aliases},null,2)+'\n';
  if(process.argv.includes('--check')) {
    assert.equal(index,fs.readFileSync('manifest.json','utf8'),'Stale environment manifest');
  } else publish('manifest.json',index);
  if(process.argv.includes('--runtime')) {
    for(const file of active) publish(path.join(runtime,file),fs.readFileSync(file));
  }
  console.log('Environment index verified', active.size, 'sheets and', Object.keys(frames).length, 'entries');
}
// Home. A low foreground step makes room for the reverse-facing door.
scene('W001','home',[164,279,1374,883],[0,0,8,6.4],'木梁、墙板、挂画、钟、壁架、藤蔓、木纹、日照、编织地毯、左下绿植布篮、台阶和屋外花园。','两扇门、雨柜、书架、窗与短帘、沙发、犬窝、犬屋、灯、门垫、双碗、绳钩、沥架及陈列柜独立于背景。');
const daytime=scenes.W001[0];
daytime.when='day';
const moonlight=sheet('scene-home-night.png');
for(const edge of ['width','height'])assert.equal(moonlight[edge],sheets[daytime.file][edge]);
scenes.W001.push({...daytime,file:'scene-home-night.png',when:'night'});
bases.W001.night='墙面、地板与日景共用定位。室外是青蓝色月光，左侧地板靠近夜灯，窗下没有日光和树影。';
add('doorkit',`- - - -
- - - -
- - - -
h.window h.window.half h.window.open -`,{
  'h.window':{scale:.00754,offset:[0,.02],contact:{hand:[.44,.48],opening:[.29,.48]}},
});
const seat={scale:.0069,offset:[0,-.19],contact:{seat:[.35,.55],hand:[.85,.5]},depth:.82};
const nest={scale:.00517,contact:{seat:[.5,.47],head:[.26,.59],hand:[.58,.65]},depth:.64};
const bowl={scale:.00341,depth:.60,contact:{water:[.282,.396],food:[.72,.396],hand:[.52,.74]}};
add('comfort',`h.sofa h.sofa.pressed h.hook d.hook_item
h.nest h.nest.pressed h.nest.turn P36.pad
h.light h.light.dim h.light.on -
h.mat h.mat.wet h.mat.flip h.mat.flipWet`,{
  'h.sofa':seat,
  'h.hook':{scale:.00304,offset:[0,.84],depth:.73,contact:{hand:[.46,.69],ring:[.45,.62]}},
  'd.hook_item':{scale:.00368,anchor:[.47,.16],contact:{ring:[.47,.16],clip:[.77,.91]}},
  'h.nest':nest,'h.nest.turn':{...nest,scale:.00521},
  'P36.pad':{mw:.94,contact:{seat:[.5,.42]}},
  'h.light':{scale:.00251,offset:[-.105,.27],contact:{hand:[.5,.8]}},
  'h.mat':{scale:.00455,offset:[.015,.24],anchor:[.5,.5],kind:'ground',contact:{paw:[.34,.65],hand:[.84,.85]}}
},4,4,{3:[940,0,1254,349],7:[940,350,1254,626]});
add('house',`P36 P36.open P36.empty P42
P41 P41.open P39 P42.roll
h.bowl h.bowl.empty h.bowl.water h.bowl.food
h.bowl.low book book.open -`,{
  'P36':{scale:.00596,offset:[.02,-1.37],depth:.83,contact:{seat:[.34,.75],opening:[.33,.69],hand:[.72,.45],pad:[.47,.78]}},
  'P42':{mw:1.58,offset:[.03,-.1],depth:.84,contact:{seat:[.49,.76],opening:[.49,.66],hand:[.65,.18]}},
  'P41':{scale:.00390,offset:[.132,.615],depth:.91,contact:{hand:[.51,.5],book:[.49,.57],opening:[.49,.57]}},
  'P39':{mw:.64,offset:[.051,.69],depth:.8,contact:{hand:[.51,.41],ring:[.19,.39],umbrella:[.49,.39],coat:[.78,.39]}},
  'P42.roll':{mw:.61,contact:{hand:[.49,.13]}},
  'h.bowl':bowl,'book':{mw:.28,anchor:[.5,1],contact:{hand:[.47,.61]}},'book.open':{mw:.42,anchor:[.49,.56],contact:{hand:[.47,.61]}},
});
alias('h.nest','P37');alias('h.bowl','P33');alias('h.mat','P38');alias('P39','P39.empty');alias('P41.open','P41.empty');alias('P42.roll','P42.closed');
function detail(source,key,a,b,c,d,anchor=[.5,1]){
  const f=frames[id(source)],x=Math.round(f.w*a),y=Math.round(f.h*b),w=Math.round(f.w*(c-a)),h=Math.round(f.h*(d-b));
  frames[id(key)]={...slice(f,x,y,w,h),ax:Math.round(w*anchor[0]),ay:Math.round(h*anchor[1]),partOf:id(source)};
}
detail('h.window','h.pattern',.57,.02,.94,.86);
detail('h.nest','P37.rim',.04,.64,.96,.98);
detail('P42','P42.awning',.10,.01,.87,.32);

scene('W002','atrium',[125,309,1752,727],[0,0,39,16],'鱼鳞瓦、铜管、廊窗、吊灯、墙钟、花坛、拼花地砖与南阶。','铜信箱、转片地图、慢门、送笺邻人与便笺均独立。');
scene('W004','courtyard',[234,440,1492,804],[0,0,32,22],'远廊瓦檐与花园、远处住户门、露天石砖、明暗与积水、下缘草地。','门套、近廊柱、花箱、砖鱼、长凳与推车均独立。');
scene('W005','ginkgo',[52,152,1698,854],[0,0,39,26],'远树、苔壁、花丛、夕黄草道与日照。','五株近景银杏按树根位置单独渲染，长椅、爪印、翻叶、草边空场与街猫独立。');
// Project edge-aligned rectangles so the vertical architecture keeps its native aspect ratio.
function planes(key,xs,ys){
 const base=scenes[key][0],{file}=base,{width:w,height:h}=sheets[file];
 const ls=[];let px=0;
 for(let i=1;i<xs.length;i++)for(let j=1;j<ys.length;j++){
   const [x0,l]=xs[i-1],[x1,r]=xs[i],[y0,t]=ys[j-1],[y1,b]=ys[j];
   if(x1<=x0||y1<=y0||l>=r||b>=t)throw Error(key+' plane order');
   px+=(x1-x0)*(y1-y0);
   ls.push({file,layer:'background',sourceRect:[x0,y0,x1-x0,y1-y0],worldBounds:[l,b,r,t].map(round)});
 }
 if(px!==w*h)throw Error('Unmapped pixels '+key);scenes[key]=ls;
}
function horizontal(key){
 const {file,floorRect:[x0,y0,x1,y1],floorBounds:[l,b,r,t],worldBounds:[L,,R]}=scenes[key][0],{width:w,height:h}=sheets[file],my=(r-l)/((x1-x0)*.74);
 planes(key,[[0,L],[w,R]],[[0,t+y0*my],[y0,t],[y1,b],[h,b-(h-y1)*my]]);
}
horizontal('W002');horizontal('W004');
function inlay(key,source,rect,worldWidth){
 const [x,y,w,h]=rect,file='scene-'+source+'.png';sheet(file);
 frames[key]={file,x,y,w,h,ax:w>>1,ay:h,worldScale:round(worldWidth/w),partOf:file};
}
inlay('DEC8.W004.1','courtyard',[522,74,215,78],4.3);
inlay('DEC8.W002.1','atrium',[478,4,246,95],5.9);
inlay('DEC8.W005.1','ginkgo',[4,424,254,112],6.02);

scene('S6-001','ballpark',[214,252,958,752],[0,0,14,16],'老砖带、藤蔓、远村、硬球场地面与线、左上落叶、软院草坪和外缘、石质便道。','门、铁门、球箱、球、球网、小拱、角墙、粉笔槽、等候凳、双门和右边可受压包边分层。');
planes('S6-001',[[0,-4.02688],[214,0],[958,14],[1116,16.5],[1210,18.2],[1304,21],[1635,27.23]],[[0,22.42],[252,16],[337,13],[694,2],[752,0],[962,-5.35]]);
inlay('OBJ7.S6-001.stripe','ballpark',[350,190,289,34],5.43);
const store={scale:.00593,offset:[-.365,-.06],depth:.89,contact:{hand:[.71,.75],opening:[.69,.78]}};
const archdoor={scale:.00873,depth:.92,contact:{hand:[.61,.59],opening:[.5,.89]}};
const civicSeat={scale:.00679,depth:.8,contact:{seat:[.49,.31],hand:[.38,.35]}};
add('post',`m.store_01 m.store_01.open m.movable_02 m.movable_02.overlay
m.door_03 m.door_03.open SLOT7.W002.linked_01 SLOT7.W002.linked_01.open
c.movable_01 c.movable_01.brake c.optics_02 c.optics_02.join
c.rest_03 c.rest_03.pressed SLOT7.W004.focus SLOT7.W004.focus.loaded`,{
  'm.store_01':store,'m.store_01.open':{...store,anchor:[.469,1]},
  'm.movable_02':{mw:1.37,offset:[1,-.41],contact:{hand:[.5,.46],ring:[.5,.46]}},
  'm.movable_02.overlay':{mw:1.02,anchor:[.5,.515],contact:{ring:[.5,.515],hand:[.5,.515]}},
  'm.door_03':archdoor,'m.door_03.open':{...archdoor,contact:{hand:[.45,.59],opening:[.56,.88]}},
  'SLOT7.W002.linked_01':{scale:.00169,anchor:[.5,.5],contact:{hand:[.21,.62]}},
  'c.movable_01':{scale:.0061,depth:.79,contact:{hand:[.87,.56],wheel:[.81,.88]}},
  'c.optics_02':{scale:.00851,contact:{hand:[.39,.53],tail:[.71,.64]}},
  'c.rest_03':civicSeat,
  'SLOT7.W004.focus':{scale:.00541,depth:.51,contact:{hand:[.89,.13],wheel:[.53,.73]}},
});
alias('m.movable_02','m.movable_02.map');
const parkSeat={scale:.00595,depth:.8,contact:{seat:[.49,.56],hand:[.32,.63]}};
add('ginkgo',`prop.tree prop.tree.2 prop.tree.3
p.rest_02 p.rest_02.pressed p.contest_03
p.signal_01 SLOT7.W005.linked_01 SLOT7.W005.linked_01.flip`,{
  'prop.tree':{mw:4.59,anchor:[.5,.92],contact:{root:[.5,.92]}},
  'prop.tree.2':{mw:3.99,anchor:[.37,.92],contact:{root:[.37,.92]}},
  'prop.tree.3':{mw:4.46,anchor:[.25,.92],contact:{root:[.25,.92]}},
  'p.rest_02':parkSeat, 'p.contest_03':{mw:3.74,anchor:[.51,.56],kind:'ground',contact:{center:[.51,.56]}},
  'p.signal_01':{mw:.76,anchor:[.5,.48],kind:'ground',contact:{paw:[.72,.52]}},
  'SLOT7.W005.linked_01':{scale:.00132,anchor:[.5,.58],contact:{stem:[.68,.91]}}
},3,3,{1:[419,0,817,414],2:[817,0,1254,414]});
const steel={scale:.0081,anchor:[.29,.91],contact:{pivot:[.29,.91],hand:[.83,.69],pin:[.82,.91]}};
const gate={scale:.00632,contact:{hand:[.72,.58],opening:[.51,.92]},depth:.93};
const lock={scale:.00665,offset:[.16,-.12],depth:.44,contact:{hand:[.73,.62],opening:[.5,.87],inner:[.5,.39],outer:[.5,.87]}};
add('ballgame',`b.door b.door.open b.iron b.iron.free
b.arch b.net b.net.pull b.chalk
b.crate b.crate.open SLOT7.S6-001.foam SLOT7.S6-001.ball
b.airlock b.airlock.outer b.airlock.inner b.rest`,{
  'b.door':gate,'b.door.open':{...gate,anchor:[.713,1]},
  'b.iron':steel,'b.iron.free':{...steel,contact:{pivot:[.29,.91],pin:[.88,.4],hand:[.88,.4]}},
  'b.arch':{mw:3.26,anchor:[.5,.92],depth:.57,contact:{opening:[.5,.8],hand:[.74,.47]}},
  'b.net':{scale:.00555,depth:.69,contact:{opening:[.5,.7],hand:[.76,.39]}},
  'b.net.pull':{scale:.00555,depth:.84,contact:{opening:[.5,.81],hand:[.76,.39]}},
  'b.chalk':{mw:.73,contact:{hand:[.52,.51],opening:[.52,.58]}},
  'b.crate':{scale:.00502,depth:.58,contact:{hand:[.51,.62],opening:[.5,.52]}},
  'b.crate.open':{scale:.00502,depth:.625,contact:{hand:[.72,.66],opening:[.5,.555]}},
  'SLOT7.S6-001.foam':{mw:.253,anchor:[.5,.5],contact:{hand:[.5,.54],nose:[.1,.52]}},
  'SLOT7.S6-001.ball':{mw:.286,anchor:[.5,.5],contact:{hand:[.5,.54],foot:[.13,.72]}},
  'b.airlock':lock,'b.rest':{mw:1.446,depth:.82,contact:{seat:[.49,.68],hand:[.5,.71]}}
});
function foreground(key,id0,x,y,mult=1,range){
 const f=frames[id(id0)],sc=f.worldScale*mult,x0=x-f.ax*sc,x1=x0+f.w*sc,y1=y+f.ay*sc/.74,y0=y1-f.h*sc/.74;
 scenes[key].push({file:f.file,layer:'foreground',sourceRect:[f.x,f.y,f.w,f.h],worldBounds:(range||[x0,y0,x1,y1]).map(round),asset:id(id0)});
}
for(const [x,y,n,z] of [[3.85,8.1,'',1],[8,5.6,'.2',.94],[14.4,8.6,'.3',.91],[22.45,4,'.2',1.16],[28.4,9,'',1.18]])foreground('W005','prop.tree'+n,x,y,z);
scene('contest','contest',[0,0,1536,1024],[0,0,8,7.2072072],'银杏下方的草边，远村与山脊、花门和边绳。','对手和犬的脚点在第690像素附近，起跳回落用同一基准。');
scenes.contest[0].baseline=690/1024;
function grid(x,y){
  const a=[];for(let j=1;j<y.length;j++)for(let i=1;i<x.length;i++)a.push([x[i-1],y[j-1],x[i],y[j]]);return a;
}
const tool={mw:.36,anchor:[.48,.56],contact:{hand:[.48,.56]}};
add('effects',`P29 P29.open P35 P35.pour
P14.scoop P14.bag P14 fx.bag
fx.puddle fx.drop fx.waste fx.food
fx.print chalk fx.chalk fx.shadow`,{
  'P29':{...tool,mw:.39},'P29.open':{...tool,mw:.43,contact:{hand:[.3,.52],toolTip:[.94,.84]}},
  'P35':{...tool,mw:.19},'P35.pour':{...tool,mw:.38,contact:{hand:[.61,.32],toolTip:[.16,.61]}},
  'P14':{...tool,mw:.14},'P14.scoop':{mw:.27,anchor:[.8,.17],contact:{hand:[.8,.17],toolTip:[.31,.86]}},
  'P14.bag':{...tool,mw:.29},'fx.bag':{mw:.18,anchor:[.52,.22]},
  'fx.puddle':{mw:.58,anchor:[.5,.5],kind:'ground'},'fx.drop':{mw:.061},'fx.waste':{mw:.28,contact:{toolTip:[.42,.93]}},
  'fx.food':{mw:.052},'fx.print':{mw:.34},'chalk':{...tool,mw:.19},
  'fx.chalk':{mw:.63,anchor:[.5,.5],kind:'ground'},'fx.shadow':{mw:.66,anchor:[.5,.55],kind:'ground'}
},4,4,grid([0,313,627,940,1254],[0,350,702,937,1254]));
add('match',`b.angle prop.fence prop.post b.soft
b.soft.pressed P.foamRack b.chalk.empty SLOT7.S6-001.foam.pressed
b.iron.open prop.shoe prop.pin SLOT7.S6-001.ball.turn
prop.brick fx.impact prop.bumper b.chalk.one`,{
  'b.angle':{mw:3.46,offset:[1.12,-.46],contact:{hand:[.35,.51],left:[.22,.62],right:[.78,.54]}},
  'prop.fence':{mw:2.16},'prop.post':{mh:1.41},
  'b.soft':{scale:.00456,anchor:[.5,.49],contact:{hand:[.11,.49],nose:[.14,.52]}},
  'P.foamRack':{mw:.79,contact:{opening:[.51,.28],hand:[.51,.28]}},
  'b.chalk.empty':{mw:.73,contact:{hand:[.52,.51],opening:[.52,.58]}},
  'SLOT7.S6-001.foam.pressed':{mw:.259,anchor:[.51,.49],contact:{hand:[.5,.54],nose:[.1,.52]}},
  'b.iron.open':{scale:.00727,anchor:[.38,.94],contact:{pivot:[.38,.94],pin:[.89,.49],hand:[.89,.49]}},
  'prop.shoe':{mw:.27},'prop.pin':{mw:.18},'SLOT7.S6-001.ball.turn':{mw:.287,anchor:[.5,.5]},'prop.brick':{mw:1.79},'fx.impact':{mw:.32,anchor:[.5,.5]},
  'prop.bumper':{mw:1.12},'b.chalk.one':{mw:.64}
});
const marker={mh:1.34};
add('civic',`prop.column prop.arch prop.arch.roses
prop.kiosk prop.portal prop.hydrangea
prop.ginkgoSign prop.ballSign prop.arcadeSign`,{
  'prop.column':{mh:2.78,anchor:[.45,.985]},'prop.arch':{mw:7.41},'prop.arch.roses':{mw:9.39},
  'prop.kiosk':{mw:4.13},'prop.portal':{mw:3.83},'prop.hydrangea':{mw:1.12},
  'prop.ginkgoSign':marker,'prop.ballSign':marker,'prop.arcadeSign':marker
},3,3,[[0,0,450,314],[450,0,995,272],[995,0,1536,302],[0,314,523,656],[523,272,1000,656],[1000,302,1536,656],[0,656,500,1024],[500,656,990,1024],[990,656,1536,1024]]);
alias('prop.ginkgoSign','G8.W004.3');alias('prop.ballSign','G8.W004.4');alias('prop.ballSign','G8.W005.5');alias('prop.arcadeSign','prop.waymark');
foreground('W002','prop.kiosk',4.84,7.3);foreground('W002','prop.portal',18.5,7.3);
foreground('W002','prop.portal',3,.38,.768);
foreground('W004','prop.kiosk',3,.47,.833);
foreground('W004','prop.portal',6.5,.75,.937);
foreground('W004','prop.arch',0,0,1,[5.39,8.75,13.08,13.02]);
foreground('W004','prop.arch.roses',0,0,1,[11.72,8.45,21.79,13.02]);
for(const x of [6,12.45,21])foreground('W004','prop.column',x,6);
foreground('S6-001','prop.fence',0,0,1,[-.38,-.06,2.73,1.85]);
for(const suffix of ['','.half','.open'])split(id('h.window'+suffix),.88);

const newSide={scale:.00391,offset:[-.061,-.462],depth:.915,contact:{hand:[.57,.55],opening:[.56,.91],flap:[.48,.795]}};
const newFront={scale:.00432,offset:[.663,-.626],depth:.927,contact:{hand:[.69,.603],opening:[.5,.897]}};
add('joinery',`h.side h.side.flap h.side.open
h.front h.front.half h.front.open`,{
 'h.side':newSide,'h.side.open':{...newSide,anchor:[.601,1],contact:{hand:[.273,.578],opening:[.66,.87]}},
 'h.front':newFront,'h.front.half':{...newFront,contact:{hand:[.45,.66],opening:[.65,.87]}},
 'h.front.open':{...newFront,contact:{hand:[.27,.64],opening:[.5,.897]}}
},3,2);
for(const suffix of ['','.open']){
  alias('h.front'+suffix,'prop.frontgate'+suffix);
  frames['prop.frontgate'+suffix].offset=[0,-.17];
}
const moonWindow={scale:.00642,offset:[0,.02],depth:.88,contact:{hand:[.427,.48],opening:[.29,.487]}};
const moonDoor={...newFront,scale:.00530};
const outsideLatch={scale:.00477,offset:[0,-.08],depth:.925,contact:{hand:[.745,.58],opening:[.51,.87],flap:[.512,.78]}};
add('night',`h.window.night h.window.half.night h.window.open.night
h.front.night h.front.half.night h.front.open.night
prop.backgate prop.backgate.flap prop.backgate.open`,{
  'h.window':moonWindow,
  'h.front':moonDoor,
  'h.front.half':{...moonDoor,contact:{hand:[.463,.64],opening:[.681,.877]}},
  'h.front.open':{...moonDoor,contact:{hand:[.24,.64],opening:[.495,.89]}},
  'prop.backgate':outsideLatch,
  'prop.backgate.open':{...outsideLatch,offset:[0,-.125],contact:{hand:[.439,.622],opening:[.624,.874],flap:[.382,.762]}},
},3,3,grid([0,418,828,1254],[0,327,743,1254]));
add('cabinet',`h.closet h.closet.open h.closet.coat
h.closet.umbrella h.closet.empty prop.pantry
h.shelf h.shelf.open h.shelf.taken`,{
 'h.closet':{scale:.00503,offset:[.34,-.61],depth:.924,contact:{hand:[.5,.689],coat:[.359,.414],umbrella:[.65,.414]}},
 'prop.pantry':{mw:1.265,contact:{food:[.37,.39],water:[.7,.396]}},
 'h.shelf':{scale:.00415,offset:[-.039,-.641],depth:.93,contact:{hand:[.5,.783],book:[.5,.788]}}
},3,3);
let portions=[],levels={};
for(let w=0;w<=4;w++)for(let f=0;f<=4;f++){
 const k='h.bowl.'+w+'.'+f;
 portions.push(k);levels[k]={scale:.003122,depth:.579,contact:{water:[.283,[.44,.524,.472,.408,.376][w]],food:[.713,[.446,.501,.432,.401,.343][f]],hand:[.513,.734]}};
}
add('portions',portions.join(' '),levels,5,5);
const towel={scale:.001409,anchor:[.49,.21],contact:{hand:[.485,.16],paw:[.5,.779]}};
add('clothes',`P01 P05 P10 -
P22 P24 P19 P26
P26.open P26.clip P26.loop P40.fold
P40.0 P40.1 P40.2 P40.4`,{
  'P01':{mw:.51,contact:{hand:[.47,.102]}},
  'P05':{mw:.555,contact:{hand:[.49,.124]}},
  'P10':{mh:.725,contact:{hand:[.407,.258]}},
  'P22':{mw:.26,contact:{hand:[.37,.13],ring:[.493,.77]}},
  'P24':{mw:.38,contact:{hand:[.268,.24]}},'P19':{mw:.58,contact:{hand:[.305,.159]}},
  'P26':{mw:.37,contact:{hand:[.46,.193],clip:[.405,.799]}},
  'P26.open':{mw:.643,contact:{hand:[.68,.206],clip:[.334,.832]}},
  'P26.clip':{mw:.075,contact:{hand:[.539,.333],ring:[.473,.742]}},
  'P26.loop':{mw:.112,anchor:[.515,.302],contact:{hand:[.515,.302]}},
  'P40.fold':{mw:.307,contact:{hand:[.44,.34]}},'P40':towel
},4,4,grid([0,313,627,940,1254],[0,337,627,940,1254]));
detail('P22','P22.ring',.365,.545,.654,.982,[.5,.5]);alias('P40.0','P40');alias('P40.4','P40.wet');
// Full-length steel shaft, with the hand attached directly to the straight
// walnut grip above its curved return. The decorative crown clears the hair.
add('parasol','P10.open',{'P10.open':{scale:.001532}},1,1);
const parasol=frames['P10.open'];
parasol.hand=[627-parasol.x,1040-parasol.y];

const rail={scale:.002443,offset:[-.04,.69],depth:.85,contact:{hand:[.51,.345],ring:[.17,.298],umbrella:[.49,.31],coat:[.79,.31]}};
add('laundry',`d.entry d.entry.wet d.entry.coat d.entry.umbrella
d.entry.full d.entry.coatTowel d.entry.umbrellaTowel P40.3
P39.umbrella P39.wet P39.full P42.fold`,{
 'd.entry':{scale:.002344,offset:[.086,-.47],depth:.76,contact:{hand:[.501,.15],left:[.331,.145],right:[.672,.145]}},
 'P40.3':{...towel,scale:.001239},
 'P39':rail,
 'P42.fold':{mw:.62,contact:{hand:[.46,.14]}}
},4,3);
add('enclosure',`prop.fence.west prop.fence.east prop.cable
prop.fence.long prop.fence.ivy b.soft.corner`,{
 'prop.fence.west':{mh:3.18},'prop.fence.east':{mh:3.18},'prop.cable':{mh:3.8},
 'prop.fence.long':{mw:5.56},'prop.fence.ivy':{mw:4.98},'b.soft.corner':{mw:1.45,contact:{hand:[.63,.73],nose:[.84,.58]}}
},3,2,grid([0,603,1155,1536],[0,660,1024]));
// Join on the centre of each end post. The daisies and vine extend past
// the hardware in both directions, so crop edges are not suitable pivots.
function frontMesh(asset,firstPost,lastPost,left,right){
 const f=frames[asset],unit=(right-left)/(lastPost-firstPost);
 const x0=left-(firstPost-f.x)*unit;
 const y0=-.06, y1=y0+f.h*1.91/209;
 foreground('S6-001',asset,0,0,1,[x0,y0,x0+unit*f.w,y1]);
}
frontMesh('prop.fence.long',65,544,3.715,8.776);
frontMesh('prop.fence.ivy',664,1085,8.776,13.88);
const poleHeight=6.06,postSpacing=poleHeight*(540-57)/588;
for(let i=0;i<3;i++)for(const x of [0,14]){
 const low=postSpacing*i-.06;
 foreground('S6-001',x?'prop.fence.east':'prop.fence.west',0,0,1,[x-.31,low,x+.31,low+poleHeight]);
}
for(let i=0;i<2;i++)foreground('S6-001','prop.cable',0,0,1,[16.12,1.9+i*5.5,16.55,7.61+i*5.5]);
alias('book','P41.book');
frames[id('b.chalk.one')].hand=[104,64];
frames['SLOT7.S6-001.ball.turn'].hand=[104,107];

write();
