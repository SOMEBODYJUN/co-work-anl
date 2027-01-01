// Check texture provenance, identity of retained RGBA bytes, all attachment points,
// and the frame on both sides of each authored contact. No pixel is redrawn.
const fs=require('node:fs')
const path=require('node:path')
const assert=require('node:assert/strict')
const {PNG}=require('pngjs')
const {hash}=require('./sheets.cjs')
const {frames,clips,sheets,contacts}=require('./manifest.json')
const target=process.argv.includes('--runtime')
  ?path.resolve(__dirname,'../../../../integrations/pineapple-neighborhood/assets')
  :path.join(__dirname,'generated')
const sourceOf=id=>id.replace(/\.(home|P\d\d)$/,'')
const variants=id=>id.startsWith('dog.')?['P24','P19']:id.startsWith('owner.')?['home','P01','P05']:[]
const read=p=>fs.readFileSync(p)
const stats={sheets:0,retainedRGBA:0,edgeRGBA:0,frames:0,contacts:0,variants:0}
const contactsAt={}
for(const [name,c]of Object.entries(clips)){
  assert(c.frames.length===c.ms.length&&c.ms.every(t=>Number.isInteger(t)&&t>0),name)
  for(const id of c.frames)assert(frames[id],name+' missing '+id)
  if(!contacts[name])continue
  const {contactMs,anchor}=contacts[name]
  let elapsed=0,index=0
  while(index<c.ms.length&&elapsed<contactMs)elapsed+=c.ms[index++]
  assert(elapsed===contactMs&&index>0&&index<c.frames.length,name+' invalid timing')
  const to=c.frames[index]
  assert(frames[to][anchor],name+' missing anchor '+anchor)
  ;(contactsAt[to]??=new Set()).add(anchor)
  stats.contacts++
}
for(const who of ['dog','owner']){
  for(const d of ['N','NE','E','SE','S','SW','W','NW']){
    const walk=clips[who+'.walk.'+d]
    assert(walk.loop&&new Set(walk.frames).size===8&&walk.frames.every(id=>frames[id].dir===d),who+' '+d)
    assert(new Set(walk.frames.map(id=>frames[id].worldScale)).size===1)
  }
  for(const dir of ['E','W']){
    const once=who==='dog'?['chin','paw','eat','drink','pee','poop']:['clip','release','wipe','pet','pour','feed','cleanup','reach','push','pull']
    for(const gesture of once){
      const name=who+'.'+gesture+'.'+dir,c=clips[name]
      assert(!c.loop&&c.frames[0]===who+'.'+dir+'.0'&&c.frames.at(-1)===c.frames[0],name)
    }
  }
}
for(const [file,sheet]of Object.entries(sheets)){
  const output=read(path.join(target,file))
  const input=read(path.join(__dirname,sheet.source))
  assert(hash(input)===sheet.sourceSha256&&hash(output)===sheet.sha256,file+' hash')
  const source=PNG.sync.read(input),runtime=PNG.sync.read(output)
  assert(source.width===runtime.width&&source.height===runtime.height&&sheet.width===source.width&&sheet.height===source.height,file)
  const src=source.data,dst=runtime.data
  let kept=0,edge=0
  for(let i=0;i<dst.length;i+=4){
    if(!dst[i+3]){
      if(src[i+3]>=128||dst[i]||dst[i+1]||dst[i+2])throw Error(file+' silhouette damage at '+i)
      continue
    }
    ++kept
    if(src[i+3]<128)++edge
    if(src.readUInt32LE(i)!==dst.readUInt32LE(i))throw Error(file+' RGBA changed at '+i)
  }
  assert(kept===sheet.alphaAudit.retainedAlpha&&edge===sheet.alphaAudit.edge,file)
  stats.retainedRGBA+=kept
  stats.edgeRGBA+=edge
  stats.sheets++
  const members=Object.entries(frames).filter(([,f])=>f.file===file)
  assert.equal(members.length,sheet.count,file)
  for(const [id,f]of members){
    assert(f.worldScale>0&&f.w>0&&f.h>0&&f.x>=0&&f.y>=0&&f.x+f.w<=sheet.width&&f.y+f.h<=sheet.height,id)
    const opaque=(x,y)=>dst[4*(f.x+x+sheet.width*(f.y+y))+3]>=128
    const shoeAt=x=>opaque(x,f.ay-1)&&!opaque(x,f.ay)
    if(f.file==='char-owner-sitting.png') {
      assert(Math.abs((f.ay-f.seat[1])*f.worldScale-.5382)<1e-5,id+' seated sole plane')
      assert(f.ax===f.seat[0],id+' hip centre')
      assert(shoeAt(f.ax-27)&&shoeAt(f.ax+27),id+' both shoes on floor')
    }
    const sourceId=sourceOf(id)
    if(/^owner\.handle\.[EW]\./.test(sourceId))assert(shoeAt(f.ax)&&opaque(...f.palm),id+' heel or hand')
    if(/^owner\.(handle|reach)\.[NS]\./.test(sourceId)){
      const name=sourceId.slice(0,-2),c=clips[name]
      assert(!f.tool&&opaque(...f.palm),id+' expected a visible empty hand')
      assert(shoeAt(f.ax-15)&&shoeAt(f.ax+15),id+' grounded feet')
      if(sourceId.endsWith('.2')){
        const high=name.startsWith('owner.reach.'),height=(f.ay-f.palm[1])*f.worldScale
        assert(high?height>=1.4&&height<=1.6:height>=.9&&height<=1,id+' palm height')
        assert(c.frames[2]===sourceId&&c.frames.every(key=>frames[key].dir===f.dir),name)
        assert(!c.loop&&c.frames.at(-1)==='owner.'+f.dir+'.0',name)
        assert(contacts[name].anchor==='palm'&&contacts[name].contactMs===c.ms[0]+c.ms[1],name)
        assert.deepEqual(c.ms,clips[name.slice(0,-1)+'E'].ms)
      }
    }
    if(/^owner\.handle\.[EW]\.2$/.test(sourceId)){
      const height=(f.ay-f.palm[1])*f.worldScale
      const reach=(f.palm[0]-f.ax)*f.worldScale*(f.dir==='W'?-1:1)
      assert(height>=.90&&height<=1.05&&reach>.34,id+' handle out of reach')
      assert(!f.tool,id+' expected an empty hand')
      const name='owner.handle.'+f.dir,c=clips[name]
      assert(!c.loop&&c.frames[2]===sourceId&&c.frames.at(-1)==='owner.'+f.dir+'.0',name)
      assert(contacts[name].anchor==='palm'&&contacts[name].contactMs===c.ms[0]+c.ms[1],name)
    }
    if(sourceId===id){
      for(const item of variants(id)){
        const wearing=frames[id+'.'+item]
        assert(wearing&&wearing.worldScale===f.worldScale&&wearing.dir===f.dir,id+' costume '+item)
        assert(wearing.file!==f.file||wearing.y>=f.y+f.h||wearing.y+wearing.h<=f.y,id+' duplicate costume '+item)
        stats.variants++
      }
    }
    for(const [joint,p]of Object.entries(f))if(Array.isArray(p)){
      assert(p.length===2&&p.every(Number.isInteger)&&p[0]>=0&&p[1]>=0&&p[0]<f.w&&p[1]<f.h,id+' '+joint)
    }
    for(const joint of contactsAt[sourceId]??[]){
      const [px,py]=f[joint]
      let alpha=0
      for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){
        const p=(f.x+px+x+sheet.width*(f.y+py+y))*4
        alpha=Math.max(alpha,dst[p+3])
      }
      assert(alpha>=128,id+' '+joint+' misses the drawn silhouette')
    }
    stats.frames++
  }
}
assert.equal(stats.frames,Object.keys(frames).length)
assert.deepEqual(fs.readdirSync(path.join(__dirname,'sources')).filter(x=>x.endsWith('.png')).sort(),
  Object.values(sheets).map(s=>path.basename(s.source)).sort())
console.log(JSON.stringify(stats))
