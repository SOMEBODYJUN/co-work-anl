// The ginkgo block, morning through lamplight. Indigo coat, white spotted
// dog, amber lead from the owner's animated palm to the ring under the jaw.
// Paint ground, far shells, feet, cushions, near rims, then light and weather.
// The actor atlas supplies both ears, all eight headings and contact anchors.
import { actionPose, art, clips, clipFor, frameAt, frameFor, frames, PROJECTION, sourceAnchor, unit, type Frame } from "./presentation";
import { distance, point, type Point } from "../world/paths";
import { compass, hour, rain, type State } from "./state";
import { sources } from "./catalog";
import { targets, type Target } from "./map";
import { boutPhase, dogHeight } from "./contest";
import type { Simulation } from "./simulation";

const sheets=import.meta.glob("../assets/neighborhood/*.png",{query:"?url",import:"default",eager:true}) as Record<string,string>;
// Logical metres and input coordinates do not depend on display density. The
// source canvas retains three native samples per logical pixel, not the old
// 512px intermediate that discarded the character and generated room detail.
const W=512,H=342,DENSITY=3;
const clamp=(v:number,l:number,h:number)=>Math.min(h,Math.max(l,v));
const evening=(d:State)=>hour(d)>=19||hour(d)<6;
function status(d:State,t:Target){
  const k=t.key;
  if(d.sit===t.id)return "pressed";
  switch(k){
    case "front":return d.front?"open":"";
    case "side":return d.doorPass?"flap":d.side?"open":"";
    case "window":return ["","half","open"][d.window];
    case "light":return ["","dim","on"][d.lamp];
    case "mat":return d.mat?(d.matWet[1]?"flipWet":"flip"):d.matWet[0]?"wet":"";
    case "entry":return ["","wet","umbrella","umbrellaTowel","coat","coatTowel","full","full"][
      Number(d.coat==="rack")*4+Number(d.umbrella==="rack")*2+Number(d.towelHung)];
    case "closet":return !d.closet?"":d.coat==="closet"?(d.umbrella==="closet"?"open":"coat"):(d.umbrella==="closet"?"umbrella":"empty");
    case "nest":return d.rest==="nest"?"pressed":d.nestTurn?"turn":"";
    case "bowl":return frames[t.id+"."+d.water+"."+d.food]?d.water+"."+d.food:d.water?(d.food?"":"water"):d.food?"food":"empty";
    case "P36":return d.lid?(d.pad?"empty":"open"):"";
    case "P39":return "empty";
    case "movable_02":return "map";
    case "P41":return "empty";
    case "shelf":return d.book||d.displayBook?"taken":"";
    case "store_01":return d.mail?"open":"";
    case "door_03":return d.slow?"open":"";
    case "focus":return d.scene==="W002"&&d.greeted&&d.letter==="neighbor"?"give":"";
    case "movable_01":return d.planter?"brake":"";
    case "optics_02":return d.fish&&distance(t,d.owner)<1.86?"join":"";
    case "door":return d.streetGate?"open":"";
    case "iron":return d.pinned?"":"free";
    case "net":return d.hard.place==="net"||d.netPulled?"pull":"";
    case "crate":return d.crate?"open":"";
    case "airlock":return d.air==="closed"?"":d.air;
    case "soft":return d.foamPress?"pressed":"";
    case "chalk":return d.chalk?"empty":"";
    default:return "";
  }
}
export async function createStreetView(host:HTMLElement,signal:AbortSignal,initial?:State){
  const urls=new Map(Object.entries(sheets).map(([path,url])=>[path.split("/").at(-1)!,url]));
  const images=new Map<string,HTMLImageElement>();
  const requests=new Map<string,Promise<void>>();
  const queue:(()=>void)[]=[];
  let pending=0,assetError="";
  const drain=()=>{while(pending<4&&queue.length)queue.shift()!();};
  function load(file:string):Promise<void>{
    if(images.has(file))return Promise.resolve();
    const previous=requests.get(file);if(previous)return previous;
    const job=new Promise<void>((resolve,reject)=>{
      queue.push(()=>{
        if(signal.aborted){reject(new DOMException("Disposed","AbortError"));return;}
        pending++;
        const img=new Image();
        const done=(error?:Error)=>{
          img.onload=img.onerror=null;pending--;
          if(error)reject(error);
          else if(signal.aborted)reject(new DOMException("Disposed","AbortError"));
          else{
            if(!costume(file)||activeWear.has(costume(file)!))images.set(file,img);
            else requests.delete(file);
            resolve();
          }
          drain();
        };
        img.onload=()=>done();
        img.onerror=()=>done(new Error("素材未能载入："+file));
        // onload lets the browser manage decoded-image memory. Forcing 75
        // full-resolution decode() calls at once exhausts constrained hosts.
        img.src=urls.get(file)??"";
      });
    });
    requests.set(file,job);drain();return job;
  }
  const costume=(file:string)=>file.startsWith("char-")?file.match(/-(P01|P05|home|P19|P24)\.png$/)?.[1]:undefined;
  const worn=(d?:State)=>new Set(d?[
    d.coat==="worn"?"P05":d.jersey?"P01":d.homewear?"home":"",
    d.dogCoat?"P19":d.harness?"P24":""]:[]);
  const active=worn(initial);
  let activeWear=active;
  await Promise.all([...urls.keys()].filter(file=>!costume(file)||active.has(costume(file)!)).map(load));
  if(signal.aborted)return;
  let lastWear=[...active].join("/");
  function dress(d:State){
    const current=worn(d),key=[...current].join("/");if(key===lastWear)return;
    lastWear=key;activeWear=current;
    for(const file of [...images.keys()])if(costume(file)&&!current.has(costume(file)!)){
      images.delete(file);requests.delete(file);
    }
    for(const file of urls.keys())if(costume(file)&&current.has(costume(file)!))
      void load(file).catch(error=>{if(!signal.aborted)assetError=String(error);});
  }
  // The game already composites 2D source-image planes. Present that canvas
  // directly: uploading the entire 6MB surface to a second renderer on every
  // frame is especially costly in WebView2's software graphics fallback.
  const buffer=document.createElement("canvas");buffer.width=W*DENSITY;buffer.height=H*DENSITY;
  const ctx=buffer.getContext("2d",{alpha:false})!;
  ctx.imageSmoothingEnabled=false;
  host.replaceChildren(buffer);buffer.style.width="100%";buffer.style.height="100%";
  let viewZoom=1,viewX=0,viewY=0;
  let ox=0,oy=0,m=32,n=32;
  const X=(x:number)=>ox+x*m,Y=(y:number)=>oy-y*n;
  const size=(f:Frame)=>unit(f)*m;
  const socket=(f:Frame,key:string,x:number,y:number)=>{
    const p=sourceAnchor(f,key);return point(x+(p[0]-f.ax)*size(f),y+(p[1]-f.ay)*size(f));
  };
  function blit(id:string,x:number,y:number,angle=0,zoom=1,ax?:number,ay?:number){
    const f=frames[id],img=f&&images.get(f.file);if(!img)return;
    const k=size(f)*zoom,dx=ax??f.ax,dy=ay??f.ay;
    if(x+(f.w-dx)*k<-viewX/viewZoom||y+(f.h-dy)*k<-viewY/viewZoom||
      x-dx*k>(W-viewX)/viewZoom||y-dy*k>(H-viewY)/viewZoom)return;
    ctx.save();ctx.translate(x,y);if(angle)ctx.rotate(angle);
    ctx.drawImage(img,f.x,f.y,f.w,f.h,-dx*k,-dy*k,f.w*k,f.h*k);ctx.restore();
  }
  function rect(x:number,y:number,w:number,h:number,color:string){
    ctx.fillStyle=color;ctx.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h));
  }
  function line(a:Point,b:Point,color:string,width=1){
    const n=Math.max(1,Math.ceil(distance(a,b)));
    for(let i=0;i<=n;i++)rect(a.x+(b.x-a.x)*i/n,a.y+(b.y-a.y)*i/n,width,width,color);
  }
  const hits:{x:number;y:number;r:number;h:number;id:string;frame?:string;angle?:number;zoom?:number;opacity?:number}[]=[];
  function hitFrame(id:string,frame:string,x:number,y:number,angle=0,zoom=1,opacity=1){
    const f=frames[frame];if(!f)return;
    hits.push({x,y,r:Math.max(f.ax,f.w-f.ax)*size(f)*zoom,h:f.ay*size(f)*zoom,
      id,frame,angle,zoom,opacity});
  }
  function item(id:string,x:number,y:number,target=id,angle=0){blit(id,x,y,angle);hitFrame(target,id,x,y,angle);}
  let stack:{z:number;paint:()=>void}[]=[];
  const priorDoor=new WeakMap<object,string>();
  const layer=(z:number,paint:()=>void)=>stack.push({z,paint});
  function shadow(x:number,y:number,w=17){
    ctx.fillStyle="#553b4338";ctx.beginPath();ctx.ellipse(x,y-1,w/2,Math.max(2,w*.12),0,0,Math.PI*2);ctx.fill();
  }
  function ground(d:State){
    rect(0,0,W,H,evening(d)?"#2e303a":"#f4dbb5");
    for(const p of art.scenes?.[d.scene]??[]){
      if(p.when&&(p.when==="night")!==evening(d))continue;
      const img=images.get(p.file);if(!img)continue;
      const [l,b,r,t]=p.worldBounds;
      const entry=["W002","W004"].includes(d.scene)&&b<1&&["prop.portal","prop.kiosk"].includes(p.asset??"");
      const paint=()=>{
        const src=p.sourceRect??[0,0,img.naturalWidth,img.naturalHeight];
        ctx.drawImage(img,...src as [number,number,number,number],X(l),Y(t+(entry ? .96 : 0)),(r-l)*m,(t-b)*n);
      };
      if(p.layer==="foreground"&&!entry)layer(Y(b),()=>{
        const feet=d.owner;
        ctx.globalAlpha=r-l>=1&&feet.x>l&&feet.x<r&&feet.y>b&&feet.y<t?.47:1;
        paint();ctx.globalAlpha=1;
      });else paint();
    }
    if(d.scene==="S6-001"){
      if(d.mark)blit("fx.chalk",X(d.markX),Y(d.markY));
      if(d.impacts)rect(X(d.wallX)-3,Y(d.wallY)-2,7,4,"#fff6db");
    }
  }
  function object(s:Simulation,t:Target){
    const d=s.d,k=t.key;
    if(k==="crate"&&d.heldBox||k==="P22"||k==="ball"||k==="foam"||k==="hook_item"||k==="linked_01"||t.index!==undefined)return;
    let x=X(k==="airlock"?18:t.x),y=Y(k==="airlock"?0:t.y);
    if(d.scene==="W005"&&k==="focus")return;
    if(t.id.startsWith("G8.")){
      const sign=t.exit==="W004"?"prop.arcadeSign":t.exit==="W005"?"prop.ginkgoSign":"prop.ballSign";
      blit(sign,x,y);
      hits.push({x,y,r:13,h:30,id:t.id});return;
    }
    let suffix=d.scene==="W002"&&k==="focus"&&s.action?.t.key==="linked_01"?"give":status(d,t);
    const action=s.action;
    if(action?.t.id===t.id&&action.c.verb==="open_close"){
      if(!action.committed)priorDoor.set(action,suffix);
      else if(action.frame===action.contact)suffix=priorDoor.get(action)??suffix;
    }
    const base=d.scene==="W004"&&k==="side"?"prop.backgate":d.scene==="W002"&&k==="front"?"prop.frontgate":t.id;
    let id=frames[base+"."+suffix]?base+"."+suffix:base;
    if(evening(d)&&frames[id+".night"])id+=".night";
    const f=frames[id];
    if(!f)return;
    const offset=f.offset??[0,0];x+=offset[0]*m;y-=offset[1]*n;
    if(d.scene!=="W001"&&t.exit&&t.y<1)y-=.96*n;
    const kf=size(f);

    const grounded=["mat","bowl","contest_03","signal_01","chalk"].includes(k);
    const entrance=d.scene!=="W001"&&!!t.exit&&t.y<1;
    const z=grounded?-200:entrance?-100:y;
    const isSeat=d.sit===t.id||d.rest===k;
    const front=!!frames[id+".front"];
    const z0=isSeat?z-7:z;
    const covers=[s.feet("owner"),...(s.dogHere?[s.feet("dog")]:[])].some(p=>
      Math.abs(X(p.x)-x)<f.w*kf/2+.38*m&&Y(p.y)<y+.15*m&&Y(p.y)>y-f.ay*kf-.15*m);
    const alpha=covers&&!grounded&&!entrance&&!isSeat&&k!=="nest"?.34:1;
    hitFrame(t.id,id,x,y,0,1,alpha);
    layer(z0,()=>{
      ctx.globalAlpha=alpha;
      if(!grounded)shadow(x,y,Math.round(f.w*kf*.65));
      blit(front?id+".back":id,x,y,k==="iron"?d.angle*.15:0);
      if(k==="mat"&&d.matDry)blit("P40",x+17,y-4);
      if(k==="bowl"&&d.spilled)blit("fx.puddle",x-9,y+7);
      if(k==="store_01"&&d.mail&&d.letter==="box"){
        const p=socket(f,"opening",x,y);item("SLOT7.W002.linked_01",p.x,p.y);
      }
      if(k==="focus"&&d.scene==="W002"&&d.letter==="neighbor")item("SLOT7.W002.linked_01",socket(f,"hand",x,y).x,socket(f,"hand",x,y).y);
      if(k==="movable_02"){
        ctx.globalAlpha=.48;
        const pivot=socket(f,"ring",x,y);blit(t.id+".overlay",pivot.x,pivot.y,d.slide*Math.PI/180);
        ctx.globalAlpha=alpha;
      }
      if(k==="crate"&&d.crate&&d.hard.place==="crate"){
        const p=socket(f,"opening",x,y);blit("SLOT7.S6-001.ball",p.x,p.y);
      }
      if(t.id==="P.foamRack"&&d.foam.place==="rack"){
        const p=socket(f,"opening",x,y);item("SLOT7.S6-001.foam",p.x,p.y,t.id);
      }
      if(k==="net"&&d.hard.place==="net"){
        const p=socket(f,"opening",x,y);blit("SLOT7.S6-001.ball",p.x,p.y);
      }
      if(k==="P41"&&d.displayBook){const p=socket(f,"book",x,y);blit("book",p.x,p.y);}
      if(k==="P36"&&d.lid&&d.pad)blit("P36.pad",x-11,y-1);
      if(k==="signal_01"&&!d.prints)blit("SLOT7.W005.linked_01"+(Math.sin(s.now*2)>0?".flip":""),x+3,y-3);
      ctx.globalAlpha=1;
    });
    if(front)layer(z+.3,()=>{
      ctx.globalAlpha=alpha;
      if(k!=="iron"||Math.abs(d.angle)<=.01)blit(id+".front",x,y);
      if((k==="hook"&&!d.drip||k==="P39")&&d.leash==="hook"){
        const ring=socket(f,"ring",x,y);item("SLOT7.W001.hook_item",ring.x,ring.y,t.id);
      }
      ctx.globalAlpha=1;
    });
    if(isSeat)return {x:x+(f.seat?.[0]??f.ax)*kf-f.ax*kf,y:y+((f.seat?.[1]??f.ay)-f.ay)*kf,z};
  }
  const movement:Record<string,{age:number;moving:boolean;dir:number;pose:string;transition:string;phase:number;feet:Point}>={};
  let ownerTool="";
  let ownerWaist=point(0,0);
  function actor(s:Simulation,name:"owner"|"dog"|"cat",x:number,y:number,z:number,dir:number,moving:boolean,pose:string,zoom=1){
    const d=s.d,prev=movement[name];
    if(!prev||prev.moving!==moving||prev.dir!==dir||prev.pose!==pose){
      const transition=prev?.pose==="sit"&&name==="owner"&&!pose?"rise":
        prev?.pose==="sleep"&&name==="dog"&&!pose?"wake":moving?"start":prev?.moving?"stop":"";
      movement[name]={age:s.now,moving,dir,pose,transition,phase:prev?.phase??0,feet:point(x,y)};
    }
    const clock=movement[name];
    const physical=zoom>1?point(x/m,y/n):name==="cat"?s.d.cat:s.feet(name);
    const travel=distance(clock.feet,physical);
    if(moving&&travel<.2)clock.phase+=travel/(name==="owner"?.92:.84)*.64;
    clock.feet=point(physical.x,physical.y);
    let age=s.now-clock.age;
    const transition=clock.transition;
    const duration=transition==="rise"?.46:transition==="wake"?.88:.16;
    const gesture=pose||(transition&&age<duration?transition:moving?"walk":"idle");
    const clip=clipFor(name,gesture,compass[dir]);
    const c=clips[clip];
    if(gesture==="walk")age=clock.phase;
    if(s.action&&c&&(name==="owner"||!!pose)){
      const a=s.action,total=c.ms.reduce((a,b)=>a+b,0);
      const contact=art.contacts?.[clip]?.contactMs??total*.52;
      age=(a.frame<a.contact?contact*a.frame/Math.max(1,a.contact):
        contact+(total-contact)*clamp((a.frame-a.contact)/Math.max(1,a.end-a.contact),0,1))/1000;
    }
    if(zoom>1&&c&&(pose==="attack"||pose==="dodge")){
      const total=c.ms.reduce((a,b)=>a+b,0);
      age=boutPhase(d,name==="cat"?"cat":"dog",total,art.contacts?.[clip]?.contactMs??total*.5);
    }
    const base=frameAt(clip,age),selected=frameFor(base,name,d);
    const id=images.has(frames[selected]?.file)?selected:base;
    const f=frames[id];
    if(!f)return point(x,y);
    if(!d.round&&name!=="owner")hitFrame(name==="dog"?"P22":"SLOT7.W005.focus",id,x,y,0,zoom);
    if(name==="owner"){
      ownerTool=s.action&&art.contacts?.[clip]?.toolAlreadyIncluded?f.tool??"":"";
      ownerWaist=socket(f,"body",x,y);ownerWaist.y+=.05*m;
    }
    layer(z,()=>{
      shadow(x,y,(name==="owner"?.32:.63)*m*zoom);
      blit(id,x,y,0,zoom);
    });
    const anchor=name==="owner"?f.hand:f.ring;
    return point(x+((anchor?.[0]??f.ax)-f.ax)*size(f)*zoom,y+((anchor?.[1]??f.ay)-f.ay)*size(f)*zoom);
  }
  // The walking hull stays outside the furniture. Blend its offset to the
  // actual cushion socket in camera-independent pixels, even if interrupted.
  const supports:Record<string,{room:string;key:string;start:number;from:Point;offset:Point;row:number}>={};
  function support(s:Simulation,name:"dog"|"owner",key:string,feet:Point,seat?:Point&{z:number}){
    const room=s.d.scene+s.d.area;
    const end=seat?point(seat.x-feet.x,seat.y-feet.y):point(0,0);
    let prev=supports[name];
    if(!prev||prev.room!==room)prev=supports[name]={room,key,start:-1,from:end,offset:end,row:0};
    if(seat)prev.row=seat.z-oy;
    if(prev.key!==key){
      prev.key=key;prev.start=s.now;prev.from=prev.offset;
    }
    const age=s.now-prev.start;
    // The first two wake poses are still inside the rim. Extend the
    // forelegs next, then transfer the weight onto the path before walking.
    const delay=key?0:name==="dog"?.29:.12;
    const travel=key?(name==="dog"?.65:.48):name==="dog"?.65:.52;
    const t=clamp((age-delay)/travel,0,1);
    const f=t*t*(3-2*t);
    prev.offset=point(prev.from.x+(end.x-prev.from.x)*f,prev.from.y+(end.y-prev.from.y)*f);
    // Keep the body above the back panel and behind the near rim until
    // the feet cross the lip. Camera changes must not affect the order.
    const y=feet.y+prev.offset.y;
    const z=seat||t<1?Math.max(y,oy+prev.row+(name==="owner"?.45:.15)):y;
    return {x:feet.x+prev.offset.x,y,z,age};
  }
  function paint(s:Simulation){
    const d=s.d;dress(d);
    m=40;
    const home=d.scene==="W001";
    n=m*PROJECTION;
    const z=d.round?1:Math.max(.75,s.zoom);
    viewZoom=z;viewX=W*(1-z)/2;viewY=H*(1-z)/2;
    ctx.setTransform(DENSITY,0,0,DENSITY,0,0);ctx.fillStyle=evening(d)?"#2e303a":"#f4dbb5";ctx.fillRect(0,0,W,H);
    ctx.setTransform(DENSITY*z,0,0,DENSITY*z,DENSITY*viewX,DENSITY*viewY);
    const pan=clamp((z-1)*3,0,1);
    let cx=home?4+(s.feet("owner").x-4)*pan:s.feet("owner").x;
    let cy=home?3.7+(s.feet("owner").y-3.7)*pan:s.feet("owner").y;
    const plates=art.scenes?.[d.scene]?.filter(p=>p.layer==="background");
    if(!home&&plates?.length){
      const l=Math.min(...plates.map(p=>p.worldBounds[0])),b=Math.min(...plates.map(p=>p.worldBounds[1]));
      const r=Math.max(...plates.map(p=>p.worldBounds[2])),t=Math.max(...plates.map(p=>p.worldBounds[3]));
      const hw=W/(2*m*z),hh=H/(2*n*z);
      cx=r-l>=hw*2?clamp(cx,l+hw,r-hw):(l+r)/2;
      cy=t-b>=hh*2?clamp(cy,b+hh,t-hh):(b+t)/2;
    }
    ox=Math.round(W/2-cx*m);oy=Math.round(H*.5+cy*n);
    stack=[];hits.length=0;
    ground(d);
    let seated,resting;
    const list=targets(d);
    if(d.scene==="S6-001")for(const e of sources["S6-001"]){
      if(!list.some(t=>t.id===e.id)&&!e.id.startsWith("SLOT7."))list.push({...e,key:e.id.split(".").at(-1)!,at:point(e.x,e.y)});
    }
    for(const t of list){
      const seat=object(s,t);
      if(seat&&t.id===d.sit)seated=seat;
      if(seat&&t.key===d.rest)resting=seat;
    }
    const a=s.action,c=a?.c;
    const drinking=c?.sub==="drink"||c?.sub==="eat";
    const ownerFeet=s.feet("owner"),dogFeet=s.feet("dog");
    const feet=point(X(ownerFeet.x),Y(ownerFeet.y));
    const sitFrame=frames[frameFor(frameAt(clipFor("owner","sit",compass[d.owner.dir]),1000),"owner",d)];
    const hip=sitFrame&&sourceAnchor(sitFrame,"seat");
    const supportSeat=seated&&sitFrame&&hip?{...seated,
      x:seated.x-(hip[0]-sitFrame.ax)*size(sitFrame),
      y:seated.y-(hip[1]-sitFrame.ay)*size(sitFrame)}:seated;
    const body=support(s,"owner",d.sit,feet,supportSeat);
    const x=body.x,y=body.y;
    const hand=actor(s,"owner",x,y,body.z,d.owner.dir,s.ownerMove,d.sit?"sit":s.ownerPose==="rise"?"rise":actionPose(s));
    const held=[d.book&&c?.verb!=="read_evidence"?"book.open":"",d.letter==="hand"?"SLOT7.W002.linked_01":"",
      d.coat==="hand"?"P05":"",d.umbrella==="worn"?"P10.open":d.umbrella==="hand"?"P10":"",
      d.chalk?"chalk":"",d.hard.place==="carried"?"SLOT7.S6-001.ball":"",
      d.foam.place==="carried"?"SLOT7.S6-001.foam":"",d.heldBox?"OBJ7.S6-001.crate":""];
    layer(y+.75,()=>{
      if(d.leash==="waist"&&c?.verb!=="tether")blit("P26.loop",ownerWaist.x+(d.owner.dir>4?5:-5),ownerWaist.y);
      for(const item of held)if(item){
        if(ownerTool==="letter"&&item==="SLOT7.W002.linked_01"||ownerTool==="book"&&item.startsWith("book"))continue;
        const f=frames[item];if(!f)continue;
        const grip=sourceAnchor(f,"hand");blit(item,hand.x,hand.y,0,1,...grip);
      }
    });
    // Use one pose clock per participant. Repainting the street copy behind
    // the bout would restart both attack clips on every animation frame.
    if(s.dogHere&&!d.round){
      const {x:dx,y:dy,z:dogZ,age}=support(s,"dog",d.rest,point(X(dogFeet.x),Y(dogFeet.y)),resting);
      const dogPose=drinking?(c?.sub==="eat"?"eat":"drink"):a?.t.key==="P22"&&c?.verb==="care"?"chin":d.rest&&age<.65?"lie":d.sleep?"sleep":d.rest?"lie":s.dogPose||(
        c?.verb==="tether"?"chin":c?.sub==="drink"||c?.sub==="eat"?"drink":
        c?.verb==="care"&&a?.t.key==="mat"?"paw":d.quietUntil>d.clock||d.waiting?"sit":"");
      const ring=actor(s,"dog",dx,dy,drinking&&a?Y(a.t.y)+.15:dogZ,d.dog.dir,s.dogMove,dogPose);
      if(d.leash==="clipped"){
        const bends=[hand,...s.leash.slice(1,-1).map(p=>point(X(p.x),Y(p.y)-6)),ring];
        layer(Math.max(y,dy)+1,()=>{
          for(let i=1;i<bends.length;i++){
            const a=bends[i-1],b=bends[i];
            const slack=Math.min(distance(a,b)/3,s.reel?2:clamp(12-distance(a,b)*.09,1,12));
            for(let j=0;j<48;j++){
              const step=(t:number)=>point(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t+slack*4*t*(1-t));
              line(step(j/48),step((j+1)/48),d.ropeWet?"#9c4939":"#d26031",2);
            }
          }
          rect(ring.x-1,ring.y-1,3,3,"#ffd68e");
        });
      }
    }
    if(d.scene==="W005"){
      if(!d.round&&d.retreatUntil<=d.clock)actor(s,"cat",X(d.cat.x),Y(d.cat.y),Y(d.cat.y),d.cat.dir,s.catMove,"");
      d.waste.forEach((p,i)=>item(p.solid?"fx.waste":"fx.puddle",X(p.x),Y(p.y),"waste."+i));
    }
    if(d.scene==="S6-001")for(const b of [d.hard,d.foam])if(b.place==="ground"){
      const x=X(b.x),y=Y(b.y);
      shadow(x,y,8);
      layer(y+(b.z>1.2?60:0),()=>item("SLOT7.S6-001."+(b===d.foam?"foam":"ball"),x,y-b.z*m,undefined,b.spin));
    }
    const focus=s.focus;
    if(focus&&!s.action&&!s.route.length){
      const tx=X(focus.at.x),ty=Y(focus.at.y);
      rect(tx-10,ty+3,20,2,"#ffe997");rect(tx-7,ty+5,14,1,"#ab5c39");
    }
    for(const layer of stack.sort((a,b)=>a.z-b.z))layer.paint();
    if(s.route.length){
      const p=s.route.at(-1)!;
      blit("fx.print",X(p.x),Y(p.y));
    }
    if(rain(d)&&["W005","S6-001"].includes(d.scene)){
      for(let i=0;i<60;i++)rect((i*47)%W,(i*133+s.now*110)%H,1,3,"#ffefd766");
    }
    const h=hour(d);
    if(h>=19||h<6)rect(0,0,W,H,d.scene==="W001"?(d.lamp?"#20234012":"#16233b48"):"#22265380");
    if(d.round){
      stack=[];rect(0,0,W,H,"#33253cce");
      const arena=images.get(art.scenes?.contest?.[0]?.file??"scene-contest.png");
      if(arena)ctx.drawImage(arena,0,0,arena.naturalWidth,arena.naturalHeight,0,0,W,H);
      const left=d.dogX<d.catX;
      actor(s,"dog",d.dogX*64,230-dogHeight(d)*40,225,left?2:6,s.dogMove,
        d.attack?"attack":d.evade?"dodge":s.keys.has("Space")||s.keys.has("KeyS")?"lie":"",1.65);
      actor(s,"cat",d.catX*64,230,225,left?6:2,s.catMove,d.catAge>54&&d.catAge<84?"attack":"",1.65);
      for(const l of stack)l.paint();
      rect(28,34,134,7,"#5c3641");rect(W-162,34,134,7,"#5c3641");
      rect(28,34,d.dogHp*1.34,7,"#ef9b50");rect(W-28-d.catHp*1.34,34,d.catHp*1.34,7,"#b0b861");
    }

  }
  const pixel=document.createElement("canvas");pixel.width=pixel.height=1;
  const pixelContext=pixel.getContext("2d",{willReadFrequently:true})!;
  return {draw:paint,get error(){return assetError;},hit:(px:number,py:number)=>{
    const bounds=buffer.getBoundingClientRect();
    const x=((px-bounds.left)*W/bounds.width-viewX)/viewZoom;
    const y=((py-bounds.top)*H/bounds.height-viewY)/viewZoom;
    const hit=hits.filter(h=>{
      const f=h.frame&&frames[h.frame];if(!f)return Math.abs(x-h.x)<h.r&&y<=h.y+4&&y>h.y-h.h;
      const k=size(f)*(h.zoom??1),angle=-(h.angle??0),dx=x-h.x,dy=y-h.y;
      const u=(dx*Math.cos(angle)-dy*Math.sin(angle))/k+f.ax;
      const v=(dx*Math.sin(angle)+dy*Math.cos(angle))/k+f.ay;
      if(u<0||v<0||u>=f.w||v>=f.h)return false;
      const img=images.get(f.file);if(!img)return false;
      pixelContext.clearRect(0,0,1,1);
      pixelContext.drawImage(img,f.x+Math.floor(u),f.y+Math.floor(v),1,1,0,0,1,1);
      return pixelContext.getImageData(0,0,1,1).data[3]>40;
    }).sort((a,b)=>(b.opacity??1)-(a.opacity??1)||b.y-a.y||Math.abs(a.x-x)-Math.abs(b.x-x))[0];
    return hit?.id??point((x-ox)/m,(oy-y)/n);
  },dispose:()=>{buffer.remove();buffer.width=buffer.height=0;images.clear();requests.clear();}};
}
