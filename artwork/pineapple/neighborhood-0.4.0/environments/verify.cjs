// Source against index, and optionally against the merged assets installed by the game.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {PNG} = require('pngjs');
const crypto = require('node:crypto');
process.chdir(__dirname);
const root = path.resolve(__dirname, '../../../..');
const runtime = path.join(root, 'integrations/pineapple-neighborhood/assets');
const production = process.argv.includes('--runtime') ? require(path.join(runtime,'atlas.json')) : null;
const review = require(path.join(root, 'docs/pineapple-city/art-phase-2-9/manifest.json'));
const manifest = require('./manifest.json');
const {sheets, frames, scenes} = manifest;
const digest = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const pictures = {};
for (const [file, record] of Object.entries(sheets)) {
  const bytes = fs.readFileSync(file);
  const picture = pictures[file] = PNG.sync.read(bytes);
  assert.equal(digest(bytes),record.sha256,file);
  assert.equal(picture.width,record.width,file);
  assert.equal(picture.height,record.height,file);
  assert.equal(bytes[24],8,file);
  assert.equal(bytes[25],6,file);
  const original = fs.readFileSync(record.source);
  assert.equal(digest(original),record.sourceSha256,file);
  if (record.source!==file) {
    const source = PNG.sync.read(original);
    assert.equal(source.width,picture.width,file);
    assert.equal(source.height,picture.height,file);
    assert(source.data.equals(picture.data),'Changed pixels in '+file);
  }
  if (production) assert(bytes.equals(fs.readFileSync(path.join(runtime,file))),file);
}
const files = fs.readdirSync('.').filter(f=>f.endsWith('.png'));
assert.deepEqual(files.sort(),Object.keys(sheets).sort());
function inside(name, file, x, y, w, h) {
  const picture = pictures[file];
  assert(picture && [x,y,w,h].every(Number.isInteger),name);
  assert(x>=0 && y>=0 && w>0 && h>0 && x+w<=picture.width && y+h<=picture.height,name);
}
const amounts = new Set();
for (const [key, f] of Object.entries(frames)) {
  inside(key,f.file,f.x,f.y,f.w,f.h);
  assert(f.worldScale>0 && Number.isFinite(f.worldScale),key);
  for (const [part, p] of Object.entries(f)) {
    if (!Array.isArray(p) || part==='offset') continue;
    assert(p[0]>=0 && p[0]<=f.w && p[1]>=0 && p[1]<=f.h,key+' '+part);
  }
  if (/^OBJ7\.W001\.bowl\.[0-4]\.[0-4]$/.test(key)) {
    assert(f.water[0]<f.food[0],key);
    amounts.add([f.file,f.x,f.y].join('/'));
  }
  const a = frames[key+'.back'], b = frames[key+'.front'];
  if (a||b) {
    assert(a && b && a.file===f.file && b.file===f.file,key);
    assert(a.x===f.x && b.x===f.x && a.y===f.y && a.w===f.w && b.w===f.w,key);
    assert(a.h+b.h===f.h && a.y+a.h===b.y,key);
    assert(a.ay-a.h===b.ay && f.ay===a.ay && a.ax===f.ax && b.ax===f.ax,key);
  }
  if (f.file.startsWith('prop-')) {
    const image = pictures[f.file];
    let clear = false, visible = false;
    for(let y=f.y;y<f.y+f.h && !(clear&&visible);y++) {
      for(let x=f.x;x<f.x+f.w;x++) {
        const alpha = image.data[(y*image.width+x)*4+3];
        if(alpha<16) clear=true;
        else visible=true;
      }
    }
    assert(clear&&visible,'Empty or unmasked crop '+key);
  }
  if (production) {
    const exported = production.frames[key];
    assert(exported,key);
    for (const k of ['file','x','y','w','h','ax','ay','offset','worldScale']) {
      assert.deepEqual(exported[k],f[k],key+' '+k);
    }
  }
}
assert.equal(amounts.size,25);
const umbrella=frames['P10.open'];
const span=umbrella.w*umbrella.worldScale;
const height=umbrella.hand[1]*umbrella.worldScale;
assert(span>=1.20&&span<=1.30,span);
assert(height>=1.40&&height<=1.56,height);
const [gripX,gripY]=umbrella.hand;
const handle=pictures[umbrella.file];
// The model's painted wood retains soft alpha (253/255 at the grip).
assert(handle.data[((gripY+umbrella.y)*handle.width+gripX+umbrella.x)*4+3]>=248);
const [day,night]=scenes.W001;
assert.equal(day.when,'day');
assert.equal(night.when,'night');
assert.deepEqual(night.worldBounds,day.worldBounds);
assert.deepEqual(night.floorRect,day.floorRect);
assert.deepEqual(night.floorBounds,day.floorBounds);
assert.notEqual(day.file,night.file);
for (const item of ['window','front']) for (const state of ['','.half','.open']) {
  const key='OBJ7.W001.'+item+state;
  const normal=frames[key],alternate=frames[key+'.night'];
  assert.deepEqual(normal.offset,alternate.offset,key);
  assert.notEqual(normal.file,alternate.file,key);
  // Different leaves and folds can change the silhouette slightly. Both
  // versions must land on the same doorstep or windowsill in the room.
  for(const k of ['w','h'])assert(Math.abs(normal[k]*normal.worldScale-alternate[k]*alternate.worldScale)<.12,key);
}
for (const [scene, plates] of Object.entries(scenes)) {
  const covered = new Map();
  const samples=[];
  let area = 0, image;
  for(const p of plates) {
    const picture = pictures[p.file];
    const [l,b,r,t] = p.worldBounds;
    assert(l<r && b<t,scene);
    const [x,y,w,h] = p.sourceRect || [0,0,picture.width,picture.height];
    inside(scene,p.file,x,y,w,h);
    if(p.layer==='foreground') {
      const f = frames[p.asset];
      assert(f && f.file===p.file,scene);
      assert.deepEqual(p.sourceRect,[f.x,f.y,f.w,f.h],scene);
      continue;
    }
    if(p.when==='night') {
      assert.equal(scene,'W001');
      assert.equal(w,picture.width);
      assert.equal(h,picture.height);
      assert.equal(w,image.width);
      assert.equal(h,image.height);
      continue;
    }
    assert(!image || image===picture,scene);
    image = picture;
    for(const [sx,sy,sw,sh] of samples){
      assert(x+w<=sx || sx+sw<=x || y+h<=sy || sy+sh<=y,scene+' overlapping tiles');
    }
    samples.push([x,y,w,h]);
    for (const [u,v,X,Y] of [[x,y,l,t],[x+w,y,r,t],[x,y+h,l,b],[x+w,y+h,r,b]]) {
      const corner=u+','+v;
      if(covered.has(corner)) assert.deepEqual(covered.get(corner),[X,Y],scene+' seam');
      covered.set(corner,[X,Y]);
    }
    area += w*h;
  }
  assert.equal(area,image.width*image.height,scene);
  if(production) {
    const visible = production.scenes[scene];
    assert.equal(visible.length,plates.length,scene);
    plates.forEach((plate,i)=>{
      for(const k of ['file','sourceRect','worldBounds','layer','when']) {
        assert.deepEqual(visible[i][k],plate[k],scene+' '+i+' '+k);
      }
    });
  }
}
const fencing=key=>scenes['S6-001'].filter(p=>p.asset==='prop.fence.'+key);
function mapped(plate,axis,pixel){
  const [l,b,r,t]=plate.worldBounds;
  const [x,y,w,h]=plate.sourceRect;
  return axis==='x'?l+(pixel-x)*(r-l)/w:t-(pixel-y)*(t-b)/h;
}
assert(Math.abs(mapped(fencing('long')[0],'x',544)-mapped(fencing('ivy')[0],'x',664))<.01);
for(const side of ['east','west']){
  const posts=fencing(side);
  assert.equal(posts.length,3);
  for(let i=1;i<posts.length;i++)assert(Math.abs(mapped(posts[i-1],'y',57)-mapped(posts[i],'y',540))<.01);
}
const actors = new Set(['SLOT7.W002.focus','SLOT7.W005.focus']);
for (const {id} of review.items) {
  if(!actors.has(id)) assert(frames[id],id);
  if(production) assert(production.frames[id],id);
}
console.log('Checked source pixels, crops, layers, anchors, fill states and scene edges'+
  (production?' against the merged runtime.':'.'));
