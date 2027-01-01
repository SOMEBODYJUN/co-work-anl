// Indices follow the original sheets, starting at 1. Directions are the actor's
// direction of travel on screen. The pose scales are shared by a whole row.
const {grid,put,clip,idOf,entries,split}=require('./textures.cjs')
const directions=['N','NE','E','SE','S','SW','W','NW']
const order={card:['S','E','N','W'],diag:['SE','NE','NW','SW']}
const side=d=>d.endsWith('W')?-1:d.endsWith('E')?1:0
const orient=(w,d,f)=>Math.round(w*(.5+side(d)*(f-.5)))
function scale(sheet,i,rate) {
  const [, ,width,height]=sheet(i,1,1).origin.rect
  return sheet(i,Math.round(width/rate),Math.round(height/rate))
}
function actor(id,img,points={}) {
  return put(id,img,points,'actors')
}
function action(name,d,frames,ms,loop=false,primary=d==='E') {
  clip(name+'.'+d,frames,ms,loop)
  if(primary)clip(name,frames,ms,loop)
}
function point(img,x,y) {
  return [Math.min(img.w-1,Math.max(0,Math.round(x))), Math.min(img.h-1,Math.max(0,Math.round(y)))]
}
function nearestPixel(img,x,y,isColor,maxD=25) {
  let best=point(img,x,y)
  img.buf.forEach((v,i)=>{
    const u=i%img.w,t=Math.floor(i/img.w),d=(x-u)**2+(y-t)**2
    if(d<maxD&&isColor(v)){ best=[u,t];maxD=d }
  })
  return best
}
function person(img,d,ax,hx,hy,bx,by,extra={}) {
  const hand=nearestPixel(img,hx,hy,v=>[9,10,11,51,52].includes(v))
  return {dir:d,ax,hand,body:point(img,bx,by),head:point(img,bx,2),...extra}
}
function dalmatian(img,d,ax,rx,ry,bx,by,hx,hy,nx,ny,px,py) {
  const ring=nearestPixel(img,rx,ry,v=>[20,21,22,23].includes(v),3)
  return {dir:d,ax,ring,body:point(img,bx,by),head:point(img,hx,hy),
    nose:point(img,nx,ny),paw:point(img,px,py),ear:side(d)>0?'black':side(d)<0?'spotted':d==='S'?'black-left':'black-right'}
}
function walkSet(a,d,g) {
  const [idle,stride,pass,reverse]=g
  const at=n=>a+'.'+n+'.'+d
  clip(at('idle'),[idle],1100,true)
  clip(at('start'),[idle,pass,stride],[65,75,90])
  const cycle=[stride,pass,reverse,idle]
  clip(at('walk'),cycle,a==='owner'?146:a==='dog'?110:105,true)
  clip(at('stop'),[pass,idle],[90,140])
  clip(at('turn'),[idle,pass,idle],[65,60,80])
  if(a!=='dog'||!['E','W'].includes(d))clip(at('run'),cycle,a==='owner'?85:66,true)
}
for(const kind of ['card','diag']) {
  const owners=grid('owner-'+kind),dogs=grid('dog-'+kind)
  for(const [r,d] of order[kind].entries()) {
    const oh=[],dh=[]
    for(let j=0;j<4;j++) {
      const i=r*4+j+1
      const owner=scale(owners,i,kind==='card'?[6.2,6.08,6.16,6.2][r]:6.16)
      const {w,h}=owner
      const ax=Math.round(w/2)+(d==='E'&&j===1?1:0)
      const hx=kind==='card'?[[17,18,17,18],[7,4,14,4],[17,16,17,17],[13,17,5,17]][r][j]
        : [[4,3,6,3],[17,18,15,17],[4,4,7,4],[17,18,15,18]][r][j]
      oh.push(actor('owner.'+d+'.'+j,owner,person(owner,d,ax,hx,h-(j?13:11),ax,23)))
      const dog=scale(dogs,i,kind==='card'?[8.2,7.67,8.4,7.67][r]:7.56)
      const {w:dw,h:ht}=dog
      const ring=kind==='card'?[[.50,.50],[.745,.45],[.5,.35],[.255,.47]][r]
        :[[.74,.51],[.77,.435],[.235,.45],[.27,.535]][r]
      const x=orient(dw,d,.52),headX=orient(dw,d,kind==='card'?.75:.715)
      dh.push(actor('dog.'+d+'.'+j,dog,dalmatian(dog,d,x,dw*ring[0],ht*ring[1],
        x,ht*.535,headX,1,orient(dw,d,.97),side(d)?ht*.21:ht*.34,orient(dw,d,.665),ht-1)))
    }
    walkSet('owner',d,oh)
    walkSet('dog',d,dh)
  }
}
const cats=grid('cat')
for(const d of directions){
  const cells={E:[1,2,3,4],W:[5,6,7,8],S:[9],SE:[10],SW:[11],N:[12],NE:[13],NW:[14]}[d]
  const ids=cells.map((n,j)=>{
    const img=scale(cats,n,12.5)
    return actor('cat.'+d+'.'+j,img,{dir:d,body:point(img,img.w/2,img.h*.55),nose:point(img,orient(img.w,d,.95),4)})
  })
  if(ids.length>1)walkSet('cat',d,ids)
  else clip('cat.idle.'+d,ids,900,true)
}
for(const n of [15,16])actor('cat.pounce.'+n,scale(cats,n,12.5),{dir:'E'})
action('cat.attack','E',['cat.E.0','cat.pounce.15','cat.pounce.16','cat.E.2'],[90,115,150,110])
action('cat.dodge','W',['cat.W.3','cat.W.2','cat.W.0'],[125,95,120],false,true)
put(idOf(28),entries.get('cat.E.0').img,{dir:'E'},'actors')
const owners=grid('owner-poses',6,4)
const op=[]
// Foot x, active hand, centre of tunic. The feet stay put while an arm or a tool protrudes.
const ownerJoints=[
 [8,3,25,8,20],[8,22,20,9,18],[9,18,26,9,17],[8,18,21,8,19],[8,15,21,8,19],[8,7,22,8,18],
 [14,18,25,14,20],[18,3,20,17,18],[16,4,24,16,17],[24,13,20,24,19],[25,17,20,24,19],[30,29,22,30,18],
 [10,22,16,10,23],[10,21,8,10,23],[9,20,19,9,22],[9,3,26,9,21],[9,18,21,9,21],[9,11,25,9,21],
 [10,25,18,10,23],[10,15,22,10,20],[10,14,26,10,23],[18,3,18,18,22],[18,4,20,18,23],[20,24,25,20,22]
]
for(let n=1;n<=24;n++) {
  const d=n<=6?'E':n<=12?'W':n<=18?'E':n<=21?'S':'W'
  const image=scale(owners,n,n<=12?5.45:n<=18?5.14:5.35)
  const extras=n===16?{toe:[image.w-1,26]}:n===24?{toe:[0,27]}:n===20||n===21?{seat:[10,26]}:{}
  op[n]=actor('owner.pose.'+n,image,person(image,d,...ownerJoints[n-1],extras))
}
for(let d of ['E','W']){
  const i=d==='E'?0:6, rest='owner.'+d+'.0', reach=op[i?22:13], push=op[i?23:15], kick=op[i?24:16]
  const bend=op[1+i], crouch=op[2+i], low=op[3+i]
  action('owner.reach',d,[rest,reach,i?push:op[14]],[90,130,300])
  action('owner.push',d,[reach,push,push,reach],[90,175,110,90],true)
  action('owner.crouch',d,[rest,bend,crouch],[80,105,320])
  action('owner.lower',d,[bend,crouch,low],[90,100,350])
  action('owner.stand',d,[crouch,bend,rest],[100,125,110])
  action('owner.kick',d,[rest,i?'owner.W.2':op[17],kick,rest],[90,120,180,140])
  for(const [a,k] of [['wipe',4],['pour',5],['cleanup',6]]) {
    action('owner.'+a,d,[bend,crouch,op[i+k]],[100,130,390])
  }
  action('owner.clip',d,[bend,crouch,low,crouch],[110,110,175,170])
  action('owner.pet',d,[bend,crouch,bend,crouch],[95,220,95,260])
}
action('owner.read','E',[op[13],op[18]],[115,860])
action('owner.sit','S',['owner.S.0',op[21],op[20]],[100,140,850],false,true)
action('owner.rise','S',[op[20],op[21],'owner.S.0'],[120,140,180],false,true)
action('owner.reach','S',['owner.S.0',op[19]],[100,300])
const poses=grid('dog-poses',6,4),motion=grid('dog-motion')
const dp=[],mp=[]
// Body, collar ring, head, nose and front paw coordinates from each side view.
// Coordinates normalized within the illustrated silhouette, not the source cell.
const poseJoints=[
 [.51,.77,.46,.79,0,.98,.17,.73,.98,.54],
 [.53,.72,.45,.66,0,.98,.17,.76,.98,.58],
 [.51,.74,.53,.74,0,.99,.20,.84,.98,.61],
 [.5,.77,.65,.76,0,.99,.24,.91,.98,.68],
 [.5,.66,.74,.78,.1,.99,.38,.9,.98,.53],
 [.5,.61,.76,.76,.1,.98,.68,.71,.98,.49],
 [.53,.70,.70,.73,.05,.94,.33,.93,.98,.58],
 [.48,.65,.47,.63,0,.98,.18,.93,.37,.57],
 [.5,.67,.53,.78,.39,.98,.90,.53,.98,.27],
 [.5,.66,.51,.78,.37,.93,.94,.53,.90,.27],
 [.49,.65,.50,.63,0,.8,.22,.63,.98,.55],
 [.5,.76,.58,.8,0,.98,.27,.97,.82,.55]
]
function dogPose(id,image,d,joints) {
  let [ax,rx,ry,hx,hy,nx,ny,px,py,by]=joints
  let X=f=>(d==='E'?f:1-f)*image.w,Y=f=>f*image.h
  return actor(id,image,dalmatian(image,d,Math.round(X(ax)),X(rx),Y(ry),X(.5),Y(by),X(hx),Y(hy),X(nx),Y(ny),X(px),Y(py)))
}
for(let i=1;i<=24;i++)dp[i]=dogPose('dog.pose.'+i,scale(poses,i,i<=12?7.55:7.2),i<=12?'E':'W',poseJoints[(i-1)%12])
for(let i=1;i<=16;i++){
  if(i===11||i===15)continue // Superseded by the two individually drawn play bows.
  const d=(i-1)%8<4?'E':'W'
  const joints=i<=8?[.5,.75,.56,.75,0,.97,.23,.81,.97,.47]:
    (i-1)%4===0?[.5,.74,.51,.73,0,.97,.18,.62,.98,.47]:
    (i-1)%4===1?[.5,.73,.54,.76,0,.97,.2,.59,.98,.51]:[.5,.77,.48,.75,0,.99,.26,.91,.74,.52]
  mp[i]=dogPose('dog.motion.'+i,scale(motion,i,7.7),d,joints)
}
for(const d of ['E','W']){
  const k=d==='E'?0:4, p=i=>dp[i+(k?12:0)], m=i=>mp[i+k], rest='dog.'+d+'.0'
  const act=(name,ids,ms,loop=false)=>action('dog.'+name,d,ids,ms,loop)
  act('run',[m(1),m(4),m(2),m(3)],[90,70,75,65],true)
  act('sit',[rest,p(3),p(2)],[100,120,560])
  act('lie',[p(2),p(3),p(4),p(5)],[110,150,230,640])
  act('sleep',[p(5),p(6)],[240,1200])
  act('wake',[p(6),p(5),p(4),p(7),rest],[160,130,200,280,110])
  act('stretch',[p(4),p(7),rest],[100,340,180])
  act('stand',[p(2),p(3),rest],[110,110,180])
  act('sniff',[rest,p(7),p(9)],[110,130,340])
  act('drink',[p(9),p(10),p(9),p(10)],[160,220,165,220],true)
  act('bark',[p(1),p(11),p(1)],[90,185,150])
  act('paw',[p(2),p(8)],[160,500])
  act('pee',[rest,m(9),rest],[120,600,145])
  act('poop',[rest,m(10),rest],[130,690,155])
  act('attack',[p(7),m(12),p(12),rest],[145,100,130,105])
  act('dodge',[m(3),p(12),m(4),rest],[80,145,90,115])
  act('chin',[rest,p(1)],[110,540])
}
module.exports={scale,actor,walkSet,directions,side,person}
