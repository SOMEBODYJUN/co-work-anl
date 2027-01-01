// Every costume is a separate model-painted, full-body performance. No tint,
// overdraw, face mask, reflection, subframe transform or generated intermediate.
// Estimate the local registration of unchanged features (paws, eyes, collar,
// tools) by comparing the unaltered RGBA around each point on the two drawings.
const fs=require('node:fs')
const path=require('node:path')
const assert=require('node:assert/strict')
const {PNG}=require('pngjs')
const read=(target,file)=>PNG.sync.read(fs.readFileSync(path.join(target,file)))
function transfer(before,after,a,b,point,dx=0,dy=0,radius=8){
  const [px,py]=point
  const samples=[]
  for(let j=-10;j<=10;j+=2)for(let i=-10;i<=10;i+=2){
    const x=px+i,y=py+j
    if(x<0||x>=a.w||y<0||y>=a.h) continue
    const p=((a.y+y)*before.width+a.x+x)*4
    samples.push([i,j,p])
  }
  const left=before.data,right=after.data
  let best=Infinity,result=point
  for(let v=dy-radius;v<=dy+radius;v++)for(let u=dx-radius;u<=dx+radius;u++){
    const x=px+u,y=py+v
    if(x<0||x>=b.w||y<0||y>=b.h) continue
    let cost=((u-dx)**2+(v-dy)**2)*12
    const q=((b.y+y)*after.width+b.x+x)*4
    for(let n=0;n<samples.length;n++){
      const [i,j,p]=samples[n],r=q+(j*after.width+i)*4
      const da=Math.abs(left[p+3]-right[r+3])
      if(da>100)cost+=230
      else if(left[p+3]>60)
        cost+=Math.min(225,Math.abs(left[p]-right[r])+Math.abs(left[p+1]-right[r+1])+Math.abs(left[p+2]-right[r+2]))
      if(cost>best)break
    }
    if(cost<best){best=cost;result=[x,y]}
  }
  return result
}
module.exports=({load,target,frames,origins})=>{
  const families=new Map()
  for(const [id,base] of Object.entries(frames)){
    if(base.file==='char-owner-sitting.png')continue // all four costumes already painted together
    const who=id.split('.')[0]
    if(!['owner','dog'].includes(who))continue
    if(!families.has(base.file))families.set(base.file,[])
    families.get(base.file).push({id,base,cell:origins[id],who})
  }
  for(const [file,family] of families){
    const before=read(target,file)
    const name=file.slice(5,-4)
    for(const suit of (family[0].who==='dog'?['P24','P19']:['home','P01','P05'])){
      const sheet=name+'-'+suit
      if(process.argv.includes('--partial')&&!fs.existsSync(path.join(__dirname,'sources',sheet+'.png')))continue
      const put=load(sheet)
      const after=read(target,'char-'+sheet+'.png')
      for(const {id,base,cell} of family){
        const key=id+'.'+suit
        put(cell,key,base.dir,base.worldScale)
        const other=frames[key]
        const dx0=Math.round((other.w-base.w)/2),dy0=other.h-base.h
        const head=transfer(before,after,base,other,base.head,dx0,0,13)
        const dx=head[0]-base.head[0]
        const translate=([x,y])=>[x+dx,y+dy0]
        other.ax=base.ax+dx
        other.ay=base.ay+dy0
        other.head=head
        other.body=translate(base.body)
        if(base.seat)other.seat=translate(base.seat)
        if(base.tool)other.tool=base.tool
        if(base.ear)other.ear=base.ear
        for(const joint of ['ring','nose','paw','tongue','hand','otherHand','toolTip','clip','toe','palm']){
          if(base[joint])other[joint]=transfer(before,after,base,other,base[joint],dx,dy0,10)
        }
        assert(Math.abs(dx)<=24&&Math.abs(dy0)<=16,'inspect '+key+' change of drawing scale')
      }
    }
  }
}
