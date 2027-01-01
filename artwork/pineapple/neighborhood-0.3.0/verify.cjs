// Offline integrity and registration checks. This script never writes textures.
const fs=require('node:fs')
const path=require('node:path')
const assert=require('node:assert/strict')
const {createHash}=require('node:crypto')
const {PNG}=require('pngjs')
const {manifest}=require('./textures.cjs')
const {trace,sources,palette}=require('./cuts.json')
const index=require('./index.json')
const folder=path.resolve(__dirname,'../../../integrations/pineapple-neighborhood/assets')
const {frames:F,clips:C,sheets}=require(path.join(folder,'atlas.json'))
const images={}, coverage={}, count={}, colors=new Set(palette.map(s=>parseInt(s,16)))
const sha=bytes=>createHash('sha256').update(bytes).digest('hex')
function checkFile(file,spec){
  const bytes=fs.readFileSync(file)
  assert.equal(sha(bytes),spec.sha256,file)
  const png=PNG.sync.read(bytes)
  assert.equal(png.width,spec.width,file)
  assert.equal(png.height,spec.height,file)
  return png
}
for(const [key,src] of Object.entries(sources))checkFile(path.join(__dirname,'sources',key+'.png'),src)
for(const [file,spec] of Object.entries(sheets)){
  const png=images[file]=checkFile(path.join(folder,file),spec)
  coverage[file]=new Uint8Array(png.width*png.height)
  count[file]=0
  const {data}=png
  for(let i=0;i<data.length;i+=4){
    assert(data[i+3]===0||data[i+3]===255,file+' intermediate alpha')
    if(data[i+3])assert(colors.has(data.readUIntBE(i,3)),file+' unexpected swatch')
  }
}
const pixel=(f,x,y)=>{
  if(x<0||y<0||x>=f.w||y>=f.h)return 0
  const png=images[f.file]
  return png.data.readUInt32BE(4*((y+f.y)*png.width+x+f.x))
}
const aligns=(f,g,id)=>assert.deepEqual([f.w,f.h,f.ax,f.ay],[g.w,g.h,g.ax,g.ay],id)
const present=(obj,key)=>assert(Object.hasOwn(obj,key),'missing '+key)
const seen=new Set()
function chain(name,stack=[]){
  assert(!stack.includes(name),'cyclic source '+name)
  if(seen.has(name))return
  present(trace,name)
  const {file,layer,layers,rect}=trace[name]
  assert(file||layer||layers?.length,name+' provenance')
  if(file){
    present(sources,file)
    const src=sources[file],[left,top,w,h]=rect
    assert(left>=0&&top>=0&&w>0&&h>0&&left+w<=src.width&&top+h<=src.height,name+' source rectangle')
  }
  for(const k of layer?[layer]:layers||[])chain(k,[...stack,name])
  seen.add(name)
}
let parts=0,layers=0,anchors=0
assert.deepEqual(Object.keys(trace).sort(),Object.keys(F).sort())
for(const [name,f] of Object.entries(F)){
  chain(name)
  const {x,y,w,h,ax,ay,file}=f
  const png=images[file]
  count[file]++
  assert([x,y,w,h,ax,ay].every(Number.isInteger),name)
  assert(x>=0&&y>=0&&w>0&&h>0&&x+w<=png.width&&y+h<=png.height,name+' bounds')
  assert(ax>=0&&ax<=w&&ay>=0&&ay<=h,name+' pivot')
  let ink=0
  const far=F[name+'.back'],near=F[name+'.front']
  if(far||near){
    assert(far&&near,name+' pair')
    aligns(f,far,name); aligns(f,near,name)
    parts++
  }
  const base=file==='wardrobe.png'?F[name.slice(0,name.lastIndexOf('.'))]:null
  if(file==='wardrobe.png'){
    assert(base,name+' underlying sprite')
    aligns(f,base,name)
    layers++
  }
  for(let j=0;j<h;j++)for(let i=0;i<w;i++){
    const n=(y+j)*png.width+x+i
    assert(!coverage[file][n],name+' packing overlap')
    coverage[file][n]=1
    const texel=pixel(f,i,j)
    if(texel&255){
      ink++
      if(base)assert(pixel(base,i,j)&255,name+' detached layer')
    }
    if(far){
      const a=pixel(far,i,j),b=pixel(near,i,j)
      assert(!(a&&b)&&(a||b)===texel,name+' partition')
    }
  }
  assert(ink>0,name+' empty frame')
  if(file==='actors.png'&&/^(owner|dog)\./.test(name)){
    for(const key of ['hand','head','nose','paw','ring','seat','toe','clip']){
      if(!f[key])continue
      const [u,v]=f[key]
      assert(u>=0&&v>=0&&u<w&&v<h,name+' '+key+' bounds')
      let hit=false
      for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)if(pixel(f,u+a,v+b)&255)hit=true
      assert(hit,name+' displaced '+key)
      anchors++
    }
    for(const suffix of name.startsWith('owner.')?['P01','P05','home','jacket']:['P19','P24'])present(F,name+'.'+suffix)
  }
}
for(const file of Object.keys(sheets))assert.equal(count[file],sheets[file].count,file)
for(const [id,c] of Object.entries(C)){
  assert(c.frames.length>0&&c.frames.length===c.ms.length,id)
  assert.equal(typeof c.loop,'boolean',id)
  assert(c.ms.every(ms=>Number.isInteger(ms)&&ms>0),id)
  for(const f of c.frames)present(F,f)
}
for(const who of ['owner','dog','cat'])for(const dir of ['N','NE','E','SE','S','SW','W','NW']){
  for(const action of ['idle','start','walk','run','stop','turn'])present(C,[who,action,dir].join('.'))
  const {frames}=C[who+'.walk.'+dir]
  assert(frames.every(id=>F[id].dir===dir),who+' '+dir)
  assert.equal(new Set(frames.map(id=>trace[id].file+trace[id].cell)).size,4)
}
assert.equal(index.reference,manifest.artDirectionApproval.referenceCommit)
assert.equal(index.objects.length,44)
assert.equal(index.objects.filter(o=>o.actions.length).length,38)
const actions=new Set()
for(const [i,o] of index.objects.entries()){
  const src=manifest.items[i]
  assert.equal(o.id,src.id)
  assert.deepEqual(o.actions.map(a=>a.source),src.actionIds)
  assert.deepEqual(o.actions.map(a=>a.verb),src.capabilities)
  for(const key of [...o.states,...o.layers])present(F,key)
  for(const a of o.actions){
    actions.add(a.source)
    assert(a.clips?.length,a.source)
    for(const key of [...a.clips,a.release])present(C,key)
  }
}
assert.equal(actions.size,103)
assert.equal(index.clothing.length,20)
assert.equal(index.environment.length,16)
for(const row of [...index.clothing,...index.environment]){
  assert(row.frames.length,row.label)
  for(const key of row.frames)present(F,key)
}
for(const item of index.contacts){
  const {clip,frame,anchor,target,other,triggerMs}=item
  const c=C[clip],i=c.frames.indexOf(frame)
  assert(i>=0,frame)
  assert.equal(triggerMs,c.ms.slice(0,i).reduce((a,b)=>a+b,0),frame)
  present(F[frame],anchor)
  present(F,target)
  if(other)present(F[target],other)
}
assert.equal(index.contacts.length,9)
console.log(JSON.stringify({sources:Object.keys(sources).length,sheets:count,frames:seen.size,
  clips:Object.keys(C).length,parts,layers,anchors,actions:actions.size,contacts:index.contacts.length}))
