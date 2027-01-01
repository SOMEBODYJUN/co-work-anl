// Texture compiler only. The artwork lives in sources/*.png. All cuts are unflipped.
const { PNG } = require('pngjs')
const { readFileSync: read, writeFileSync: write, mkdirSync } = require('node:fs')
const { createHash } = require('node:crypto')
const path = require('node:path')
const assert = require('node:assert/strict')
const manifest = require('../../../docs/pineapple-city/art-phase-2-9/manifest.json')
const out = path.resolve(__dirname, '../../../integrations/pineapple-neighborhood/assets')
const sha = input => createHash('sha256').update(input).digest('hex')
const palette = ('201827 302534 45394b 594047 84584b a96843 c47b4d d7985b eab577 f3cb92 ffdeac ffe9d1 fff8eb fffffb ' +
  '30334c 3d4c76 515975 566ca1 6593c3 98b6d6 cfdce4 60626f 82828a aaa4a0 cab6a2 e5d1b7 ' +
  '504735 61623f 78784c 939047 a4ad68 bfc580 d8d591 e6d097 355949 60836a 62838b 87b9a0 b6dcc0 ' +
  '913f33 c95731 de773d f5963e fcb940 ffd45f ffdc8d 875b39 573521 674839 a07966 c39076 eabc92 f8d5b5').split(' ')
const swatches = palette.map(hex => hex.match(/../g).map(v=>parseInt(v,16)))
const entries = new Map(), sources = {}, frames = {}, clips = {}, trace = {}, cache = new Map()
const rgbKey = (r,g,b)=>(r<<16)|(g<<8)|b
const alpha = 128
function nearest(r,g,b) {
  const key=rgbKey(r,g,b)
  if (cache.has(key)) return cache.get(key)
  let best=Infinity, idx=0
  for(let i=0;i<swatches.length;i++){
    const [a,d,c] = swatches[i], dist=3*(r-a)**2+4*(g-d)**2+2*(b-c)**2
    if (dist<best) { best=dist; idx=i }
  }
  cache.set(key,idx)
  return idx
}
// Search only within a narrow gutter around the selected cell edges.
function grid(file, cols=4, rows=4, boxes={}) {
  const bytes=read(path.join(__dirname,'sources',file+'.png'))
  const {width:w,height:h,data}=PNG.sync.read(bytes)
  const col=Array(w).fill(0), row=Array(h).fill(0)
  for(let y=0;y<h;y++) for(let x=0;x<w;x++) if(data[4*(w*y+x)+3]>=alpha) {col[x]++;row[y]++}
  function cuts(total,n,hist) {
    const step=total/n
    return Array.from({length:n+1}, (_,i)=>{
      const center=Math.round(i*step)
      if (!i||i===n) return center
      let d=center
      for(let t=1;t<step*.23;t++) for (let at of [center-t,center+t]) if(hist[at]<hist[d]) d=at
      return d
    })
  }
  const xs=cuts(w,cols,col),ys=cuts(h,rows,row)
  sources[file]={sha256:sha(bytes),width:w,height:h,cuts:[xs,ys]}
  return (index,tw,th,opt={})=>{
    const c=(index-1)%cols,r=Math.floor((index-1)/cols)
    const [x0,y0,x1,y1]=boxes[index]??[xs[c],ys[r],xs[c+1],ys[r+1]]
    let l=x1,rgt=x0,b=y0,t=y1
    for(let y=y0;y<y1;y++) for(let x=x0;x<x1;x++) if(data[4*(w*y+x)+3]>=alpha) {
      if(x<l) l=x; if(x+1>rgt) rgt=x+1; if(y<t) t=y; if(y+1>b) b=y+1
    }
    assert(rgt>l&&b>t,file+' #'+index+' has no opaque content')
    if(opt.inset){const [a,d,e,f]=opt.inset;l+=a;t+=d;rgt-=e;b-=f}
    if(!tw) tw=Math.round((rgt-l)*th/(b-t))
    if(!th) th=Math.round((b-t)*tw/(rgt-l))
    const buf=new Int16Array(tw*th).fill(-1)
    // Nearest texel centres, quantized into the shared day palette.
    for(let y=0;y<th;y++) for(let x=0;x<tw;x++) {
      const i=4*((t+Math.floor((y+.5)*(b-t)/th))*w+l+Math.floor((x+.5)*(rgt-l)/tw))
      const [R,G,B,A]=data.subarray(i,i+4)
      if(A>=alpha && !(opt.key && R>opt.key[0] && G>opt.key[1] && B>opt.key[2] && opt.key[3](x,y)))
        buf[y*tw+x]=nearest(R,G,B)
    }
    return {w:tw,h:th,buf,origin:{file,cell:index,rect:[l,t,rgt-l,b-t],size:[tw,th]}}
  }
}
function masked(img, mask, note) {
  const {buf,w}=img
  return {...img,origin:{...img.origin,mask:note},buf:buf.map((v,i)=>mask(i%w, Math.floor(i/w),v)?v:-1)}
}
function put(id,img,info={},group='objects') {
  const {w,h,buf,origin}=img
  assert(buf.some(v=>v>=0),'Empty frame '+id)
  assert(!entries.has(id),'Duplicate frame '+id)
  entries.set(id,{id,img,info,group})
  trace[id]=origin
  return id
}
function split(id,mask,note) {
  const {img,info,group}=entries.get(id)
  put(id+'.back',masked(img,(...args)=>!mask(...args),'far: '+note),info,group)
  put(id+'.front',masked(img,mask,'near: '+note),info,group)
}
function clip(id,ids,ms,loop=false) {
  assert(!clips[id],id)
  if(!Array.isArray(ms))ms=ids.map(()=>ms)
  assert(ms.length===ids.length&&ids.length&&ids.every(i=>entries.has(i)),id+': '+ids)
  clips[id]={frames:ids,ms,loop}
}
function idOf(index,suffix='') {return manifest.items[index].id+(suffix?'.'+suffix:'')}
function emit() {
  mkdirSync(out,{recursive:true})
  const sheets={}
  for(const group of new Set([...entries.values()].map(e=>e.group))) {
    const list=[...entries.values()].filter(e=>e.group===group).sort((a,b)=>b.img.h-a.img.h)
    const file=group+'.png', width=512
    let x=1,y=1,rowHeight=0
    for(const {id,img:{w,h},info} of list) {
      if(x+w>=width){x=1;y+=rowHeight+2;rowHeight=0}
      frames[id]={file,x,y,w,h,ax:Math.floor(w/2),ay:h,...info}
      rowHeight=Math.max(rowHeight,h)
      x+=w+2
    }
    const height=y+rowHeight+1
    const png=new PNG({width,height})
    png.data.fill(0)
    for(const {id,img:{w,h,buf}} of list) {
      const f=frames[id]
      for(let j=0;j<h;j++)for(let i=0;i<w;i++){
        const shade=buf[j*w+i]
        if(shade<0)continue
        png.data.set([...swatches[shade],255],4*((j+f.y)*width+i+f.x))
      }
    }
    const bytes=PNG.sync.write(png)
    write(path.join(out,file),bytes)
    sheets[file]={width,height,sha256:sha(bytes),count:list.length}
  }
  write(path.join(out,'atlas.json'),JSON.stringify({version:1,frames,clips,sheets},null,2)+'\n')
  write(path.join(__dirname,'cuts.json'),JSON.stringify({alpha,palette,sources,trace},null,2)+'\n')
  console.log(Object.keys(frames).length,'frames,',Object.keys(clips).length,'clips',Object.keys(sheets))
}
module.exports={manifest,grid,masked,put,split,clip,idOf,emit,entries,frames,clips,palette,swatches}
