// Registration only. Clothing cutouts are independent images from wardrobe.png.
// Every overlay shares its base frame's canvas and foot anchor.
const {grid,put,entries,masked}=require('./textures.cjs')
const clothes=grid('wardrobe')
const homePalette=new Map([
  [14,23],[15,25],[16,11],[17,12],[18,13],
  [7,28],[8,28],[9,29],[24,28],[33,31],[51,30],[46,24],[48,25],[4,11]
])
function home({img,id,info}) {
  const shirt=new Set([14,15,16,17,18])
  const buf=img.buf.map((old,i)=>{
    const x=i%img.w,y=Math.floor(i/img.w)
    if(y<info.body[1]-8||!homePalette.has(old))return -1
    if(Math.abs(x-info.body[0])>10 && y<img.h-7)return -1
    if(shirt.has(old))return homePalette.get(old)
    if(y>=info.body[1]+5&&Math.abs(x-info.hand[0])+Math.abs(y-info.hand[1])>3)return homePalette.get(old)
    return -1
  })
  return {...img,buf,origin:{layer:id,material:'home',indices:Object.fromEntries(homePalette)}}
}
function mounted(item,name,source,bounds,permit) {
  const {img,id,info}=item
  const [left,top,w,h]=bounds
  const part=clothes(source,w,h)
  const buf=img.buf.map((v,i)=>{
    if(v<0)return -1
    const x=i%img.w,y=Math.floor(i/img.w),u=x-left,t=y-top
    if(u<0||u>=w||t<0||t>=h||!permit(x,y,v))return -1
    return part.buf[t*w+u]
  })
  const origin={...part.origin,layer:id,at:[left,top],material:name}
  put(id+'.'+name,{...img,buf,origin},{ax:info.ax??Math.floor(img.w/2),dir:info.dir},'wardrobe')
}
for(const item of [...entries.values()]){
  const {id,img,group,info}=item
  if(group!=='actors'||!info.body||!id.match(/^(owner|dog)\./))continue
  const [bx,by]=info.body
  const d=info.dir
  const col=d==='N'?3:d==='S'?1:d.endsWith('E')?2:4
  const side=col===2||col===4
  if(id.startsWith('owner.')){
    const [hx,hy]=info.hand
    const hand=(x,y)=>Math.abs(x-hx)+Math.abs(y-hy)<4
    const allow=(x,y,v)=>!hand(x,y)&&!(v===10||v===52)&&y>=by-7
    const w=side?13:18, cape=side?16:20
    mounted(item,'P05',col,[bx-Math.floor(cape/2),by-7,cape,15],allow)
    mounted(item,'P01',col+4,[bx-Math.floor(w/2),by-6,w,12],allow)
    const base=home(item)
    put(id+'.home',base,{ax:info.ax,dir:d},'wardrobe')
    // The original jacket, cuffs and trouser pixels are separate from the skin.
    const jacket=masked(img,(x,y,v)=>v>=14&&v<=18&&y>=by-8&&!hand(x,y),'indigo cloth, no hands')
    put(id+'.jacket',jacket,{ax:info.ax,dir:d},'wardrobe')
  }else{
    const [rx,ry]=info.ring
    const short=img.h<16
    const seated=img.w<23
    const depth=side?(d.length===2?11:seated?8:14):8
    const height=short?6:side?8:7
    const y=Math.max(0,by-Math.floor(height*.5))
    const bounds=[bx-Math.floor(depth/2),y,depth,height]
    // The P22 ring and collar stay proud of the rain cape and harness.
    const allow=(x,t,v)=>Math.abs(x-rx)+Math.abs(t-ry)>2&&!(v>=39&&v<=43)
    mounted(item,'P19',col+8,bounds,allow)
    mounted(item,'P24',col+12,bounds,allow)
  }
}
// Contact silhouettes are drawn over held items only during the relevant pose.
// These are actual texels of each pose. No detached generic hand or paw icon.
for(const {id,img,info,group} of [...entries.values()]) {
  if(group!=='actors')continue
  const hand=info.hand, paw=info.paw
  if(!hand&&!paw)continue
  const [x,y]=hand||paw
  const radius=hand?2:1
  const contact=masked(img,(u,v)=>Math.abs(u-x)<=radius&&Math.abs(v-y)<=radius,hand?'palm and cuff':'front paw')
  if(contact.buf.some(n=>n>=0))put(id+(hand?'.hand':'.paw'),contact,{ax:info.ax??Math.floor(img.w/2),dir:info.dir},'wardrobe')
}
