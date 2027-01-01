// Pixel-preserving PNG export. The model's RGB is copied unchanged. Its off-actor
// transparent RGB matte and low-alpha haze are cleared before use in the game.
const {PNG}=require('pngjs')
const fs=require('node:fs')
const path=require('node:path')
const {createHash}=require('node:crypto')
const assert=require('node:assert/strict')
const hash=bytes=>createHash('sha256').update(bytes).digest('hex')
const read=file=>fs.readFileSync(path.join(__dirname,file))
function gutter(hist,n){
  const spacing=hist.length/n
  return Array.from({length:n+1},(_,i)=>{
    const x=Math.round(i*spacing)
    if(i===0||i===n)return x
    for(let d=0;d<spacing*.32;d++)
      for (const j of [x+d,x-d])if(!hist[j])return j
    throw Error('no empty gutter near '+x)
  })
}
function sheet(name,cols=4,rows=4) {
  const file='char-'+name+'.png'
  const source='sources/'+name+'.png'
  const bytes=read(source)
  const png=PNG.sync.read(bytes)
  const {width,height,data}=png
  let retainedAlpha=0,cleared=0,edge=0
  const a=Buffer.from(data)
  const histX=new Int32Array(width),histY=new Int32Array(height)
  for (let p=0,i=0;p<data.length;p+=4,i++) {
    const alpha=a[p+3]
    if(alpha<128){
      // Include the native antialias fringe connected to the silhouette. Discard
      // isolated translucent matte only. Never replace source alpha by a solid fill.
      if(!alpha||Math.max(a[p-1]||0,a[p+7]||0,a[p+3-4*width]||0,a[p+3+4*width]||0)<128){
        if(alpha)cleared++
        data.writeUInt32LE(0,p)
        continue
      }
      edge++
    }
    retainedAlpha++
    histX[i%width]++
    histY[Math.floor(i/width)]++
  }
  const left=gutter(histX,cols),top=gutter(histY,rows)
  const cells=[]
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
    let x=left[c+1],y=top[r+1],x1=-1,y1=-1
    for(let v=top[r];v<top[r+1];v++)for(let u=left[c];u<left[c+1];u++){
      if(!data[(v*width+u)*4+3])continue
      if(u<x)x=u
      if(v<y)y=v
      if(u>x1)x1=u
      if(v>y1)y1=v
    }
    assert(x1>=x&&y1>=y,name+' empty cell '+cells.length)
    cells.push({file,x,y,w:x1-x+1,h:y1-y+1})
  }
  return {cells,png,source,sourceSha256:hash(bytes),alphaAudit:{retainedAlpha,edge,cleared}}
}
if(require.main===module){
  for (const input of process.argv.slice(2)){
    const [name,w=4,h=4]=input.split(':')
    const {cells}=sheet(name,+w,+h)
    console.log(name,cells.map(({x,y,w,h},i)=>(i+1)+'@'+x+','+y+' '+w+'x'+h+' '+(i%4===3?'\n':'')).join(' '))
  }
}
module.exports={sheet,hash}
