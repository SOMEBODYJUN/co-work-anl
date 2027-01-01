// The ginkgo block, morning through lamplight. Indigo coat, white spotted
// dog, amber lead from the owner's animated palm to the ring under the jaw.
// Paint ground, far shells, feet, cushions, near rims, then light and weather.
// The actor atlas supplies both ears, all eight headings and contact anchors.
import { Application, CanvasSource, Sprite, Texture } from "pixi.js";
import "pixi.js/unsafe-eval";
import atlas from "../assets/neighborhood/atlas.json";
import { distance, point, type Point } from "../world/paths";
import { compass, hour, rain, type State } from "./state";
import { sources } from "./catalog";
import { posts, roots, targets, type Target } from "./map";
import { dogHeight } from "./contest";
import type { Simulation } from "./simulation";

type Anchor=[number,number];
type Frame={file:string;x:number;y:number;w:number;h:number;ax:number;ay:number;
  water?:Anchor;food?:Anchor;hand?:Anchor;ring?:Anchor;paw?:Anchor;seat?:Anchor;head?:Anchor;nose?:Anchor};
type Clip={frames:string[];ms:number[];loop:boolean};
const frames:Record<string,Frame>=atlas.frames as unknown as Record<string,Frame>;
const clips:Record<string,Clip>=atlas.clips;
const sheets=import.meta.glob("../assets/neighborhood/*.png",{query:"?url",import:"default",eager:true}) as Record<string,string>;
const W=512,H=342;
const scale=(d:State)=>d.scene==="W001"?46:30;
const clamp=(v:number,l:number,h:number)=>Math.min(h,Math.max(l,v));
const frameAt=(id:string,age:number)=>{
  const clip=clips[id];
  if(!clip)return id;
  const length=clip.ms.reduce((a,b)=>a+b);
  let elapsed=clip.loop?age*1000%length:Math.min(age*1000,length-1);
  for(let i=0;i<clip.frames.length;i++){
    elapsed-=clip.ms[i];
    if(elapsed<0)return clip.frames[i];
  }
  return clip.frames.at(-1)!;
};

function outfit(d:State,name:string){
  return name==="owner"?[d.jersey?"P01":d.homewear?"home":"",d.coat==="worn"?"P05":""]:
    name==="dog"?[d.harness?"P24":"",d.dogCoat?"P19":""]:[];
}
function status(d:State,t:Target){
  const k=t.key;
  if(d.sit===t.id)return "pressed";
  switch(k){
    case "front":return d.front?"open":"";
    case "side":return d.doorPass?"flap":d.side?"open":"";
    case "window":return ["","half","open"][d.window];
    case "light":return ["","dim","on"][d.lamp];
    case "mat":return d.mat?(d.matWet[1]?"flipWet":"flip"):d.matWet[0]?"wet":"";
    case "entry":return "";
    case "closet":return !d.closet?"":d.coat==="closet"?(d.umbrella==="closet"?"open":"coat"):(d.umbrella==="closet"?"umbrella":"empty");
    case "nest":return d.rest==="nest"?"pressed":d.nestTurn?"turn":"";
    case "bowl":return frames[t.id+"."+d.water+"."+d.food]?d.water+"."+d.food:d.water?(d.food?"":"water"):d.food?"food":"empty";
    case "P36":return d.lid?(d.pad?"empty":"open"):"";
    case "P39":return "empty";
    case "movable_02":return "map";
    case "P41":return "empty";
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
function actionPose(s:Simulation){
  const a=s.action;
  if(!a)return s.ownerPose;
  const {verb:v,sub}=a.c;
  if(a.t.key==="mat"&&v==="care")return "wipe";
  if(a.t.key==="P22"&&v==="care")return "pet";
  if(v==="tether")return !a.align?"reach":a.committed&&s.d.leash==="waist"?"release":"clip";
  if(a.t.key==="P36"&&v==="care")return "pad";
  if(a.t.key==="linked_01"&&v==="pick_place")return "letter";
  if(v==="care"&&sub==="add")return "feed";
  if(v==="water_use")return "pour";
  if(sub==="drink"||sub==="eat")return "idle";
  if(v==="practice")return a.t.key==="foam"||a.t.key==="soft"?"crouch":"kick";
  if(v==="push_pull")return "push";
  if(v==="cleanup")return "cleanup";
  if(v==="read_evidence")return "read";
  if(v==="traverse")return "walk";
  if(v==="inspect"||v==="observe")return "idle";
  if(v==="pick_place"||v==="care"||v==="sit_rest")return "crouch";
  return "reach";
}

export async function createStreetView(host:HTMLElement,signal:AbortSignal){
  const images=new Map<string,HTMLImageElement>();
  await Promise.all(Object.entries(sheets).map(async([path,url])=>{
    const img=new Image(); img.src=url;await img.decode();
    images.set(path.split("/").at(-1)!,img);
  }));
  if(signal.aborted)return;
  const app=new Application();
  await app.init({width:W,height:H,preference:["webgl","canvas"],background:0x302534,
    autoStart:false,sharedTicker:false,antialias:false,roundPixels:true,eventMode:"none",powerPreference:"low-power"});
  if(signal.aborted){app.destroy(true,{children:true});return;}
  // Composite the indexed pixel planes at native resolution. Pixi owns the
  // presentation surface and uploads only this 512×342 backing texture.
  const buffer=document.createElement("canvas");buffer.width=W;buffer.height=H;
  const ctx=buffer.getContext("2d",{alpha:false})!;
  ctx.imageSmoothingEnabled=false;
  const source=new CanvasSource({resource:buffer,scaleMode:"nearest"});
  const texture=new Texture({source});
  const plane=app.stage.addChild(new Sprite(texture));
  host.replaceChildren(app.canvas);
  let ox=0,oy=0,m=32,n=32;
  const X=(x:number)=>Math.round(ox+x*m),Y=(y:number)=>Math.round(oy-y*n);
  function blit(id:string,x:number,y:number,angle=0,zoom=1,ax?:number,ay?:number){
    const f=frames[id],img=f&&images.get(f.file);
    if(!img)return;
    const dx=ax??f.ax,dy=ay??f.ay;
    x=Math.round(x);y=Math.round(y);
    if(x+f.w*zoom<0||y+f.h*zoom<0||x-f.w*zoom>W||y-f.h*zoom>H)return;
    if(angle||zoom!==1){
      ctx.save();ctx.translate(x,y);ctx.rotate(angle);ctx.scale(zoom,zoom);
      ctx.drawImage(img,f.x,f.y,f.w,f.h,-dx,-dy,f.w,f.h);ctx.restore();
    }else ctx.drawImage(img,f.x,f.y,f.w,f.h,x-dx,y-dy,f.w,f.h);
  }
  function rect(x:number,y:number,w:number,h:number,color:string){
    ctx.fillStyle=color;ctx.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h));
  }
  function line(a:Point,b:Point,color:string,width=1){
    const n=Math.max(1,Math.ceil(distance(a,b)));
    for(let i=0;i<=n;i++)rect(a.x+(b.x-a.x)*i/n,a.y+(b.y-a.y)*i/n,width,width,color);
  }
  function tiled(id:string,x:number,y:number,w:number,h:number){
    ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();
    for(let v=y+16*Math.max(0,Math.floor(-y/16));v<Math.min(H,y+h);v+=16)
      for(let u=x+16*Math.max(0,Math.floor(-x/16));u<Math.min(W,x+w);u+=16)
        blit("tile."+id,u+8,v+16);
    ctx.restore();
  }
  const hits:{x:number;y:number;r:number;h:number;id:string}[]=[];
  let stack:{z:number;paint:()=>void}[]=[];
  const layer=(z:number,paint:()=>void)=>stack.push({z,paint});
  function shadow(x:number,y:number,w=17){
    rect(x-w/2,y-2,w,4,"#5332434d");rect(x-w/2+3,y-3,w-6,6,"#53324338");
  }
  function ground(d:State){
    rect(0,0,W,H,"#382939");
    const home=d.scene==="W001",court=d.scene==="S6-001";
    if(home){
      const left=X(0),top=Y(6.4),bottom=Y(0),width=8*m;
      tiled("grass",0,0,W,H);
      for(let i=0;i<9;i++){
        for(const side of [left-40,left+width+40]){
          blit(i%3===1?"prop.tree":"prop.bush",side+(i%2?8:-7),top-8+i*44);
          blit("prop.tuft",side-12,top+13+i*44);
        }
      }
      rect(0,0,W,H,"#40293769");
      rect(left-7,top-47,width+14,bottom-top+65,"#955642");
      tiled("wood",left,top,width,bottom-top);
      tiled("wall",left,top-44,width,44);
      tiled("trim",left,top-14,width,16);
      rect(left-2,top-46,width+4,3,"#ffcf83");
      rect(left-4,top-42,4,bottom-top+45,"#6e3b37");
      rect(left+width,top-42,4,bottom-top+45,"#6e3b37");
      rect(left+2,top+2,6,bottom-top-3,"#562d392e");
      tiled("trim",left,bottom,width,16);
      for(let i=0;i<5;i++){
        const x=X(2.95)+i*18;
        rect(x,top+1,15,45-i%2*9,d.window?"#ffdb765e":"#ffeaae35");
      }
      if(d.lamp){
        for(let i=3;i>0;i--)rect(X(.4)-i*9,Y(4.93)-i*9,i*18,i*18,d.lamp===2?"#ffdb6530":"#ffd27915");
      }
      return;
    }
    const path=d.scene==="W005";
    tiled(path?"grass":court?"stone":"brick",ox%16-16,oy%16-16,W+32,H+32);
    if(path){
      for(let n=0;n<40;n++){
        const y=Y(7.3+.63*Math.sin(n*.35));
        tiled("edge",X(n),y-39,m,16);
        tiled("dirt",X(n),y-24,m,65);
        tiled("edge",X(n),y+41,m,16);
      }
      for(const [x,y] of roots){
        blit("DEC8.W005.1",X(x)+18,Y(y)+8);blit("prop.root",X(x),Y(y)+8);
        layer(Y(y),()=>{ctx.globalAlpha=distance(d.owner,point(x,y))<2.35?.55:1;blit("prop.tree",X(x),Y(y));ctx.globalAlpha=1;});
      }
      for(let i=0;i<70;i++){
        const x=X((i*7.13)%39),y=Y(1.38+(i*3.61)%19);
        blit("prop.tuft",x,y);
        if(i%3===0)blit("prop.bush",x-20,y+4);
        if(i%5===0)blit("SLOT7.W005.linked_01",x+12,y-6);
      }
    }else if(court){
      tiled("court",X(0),Y(16),14*m,16*m);
      tiled("red",X(0),Y(16)-30,14*m,30);
      tiled("red",X(0)-15,Y(16)-28,16,16*m+28);
      blit("OBJ7.S6-001.stripe",X(0)+28,Y(16)-6);
      tiled("grass",X(16.5),Y(13),4.5*m,11*m);
      tiled("felt",X(16.5),Y(13),4.5*m,13);
      for(const x of [14,16,21])tiled("mesh",X(x),Y(x===14?16:13),12,(x===14?16:13)*m);
      for(let i=0;i<14;i++)if(i!==2&&i!==3)blit("prop.fence",X(i)+12,Y(0));
      for(let i=0;i<4;i++)blit("prop.bumper",X(16.8+i*1.23),Y(2.13));
      for(let x=0;x<14;x+=.68)rect(X(x),Y(8.6),10,2,"#f9d07f");
      rect(X(4.1),Y(1.77),m*3,2,"#ffd78b");
      if(d.mark)blit("fx.chalk",X(d.markX),Y(d.markY));
      if(d.impacts)rect(X(d.wallX)-3,Y(d.wallY)-2,7,4,"#fff6db");
      if(d.foam.place==="rack")blit("SLOT7.S6-001.foam",X(17),Y(0));
      shadow(X(17),Y(0),12);
    }else{
      const hall=d.scene==="W002";
      const top=Y(9.75);
      tiled(hall?"wall":"masonry",X(0),top-39,40*m,56);
      tiled("eave",X(0),top-54,40*m,16);
      tiled(hall?"brick":"stone",X(0),top+17,40*m,Y(0)-top-17);
      if(!hall){
        tiled("wet",X(0),Y(4.45),32*m,28);
        for(const x of posts) {
          blit("prop.arch",X(x),Y(8.8));
          blit("prop.drain",X(x)+34,Y(8.8));
          layer(Y(6),()=>blit("prop.column",X(x),Y(6)));
        }
      }
      for(let x=1;x<37;x+=6)blit(hall?"DEC8.W002.1":"DEC8.W004.1",X(x),top-18);
    }
    if(!court){
      tiled(path?"edge":"trim",X(0),Y(0),40*m,16);
      for(let n=0;n<40;n+=2)blit("prop.bush",X(n),Y(-.9));
    }
  }
  function object(s:Simulation,t:Target){
    const d=s.d,k=t.key;
    if(k==="crate"&&d.heldBox||k==="P22"||k==="ball"||k==="foam"||k==="hook_item"||k==="linked_01"||t.index!==undefined)return;
    let x=X(t.x),y=Y(t.y);
    if(d.scene==="W005"&&k==="focus")return;
    if(k==="front"||k==="side"||t.exit&&t.y<1)y+=t.key==="side"&&d.scene==="W001"?14:43;
    if(k==="side"&&d.scene==="W001")x-=8;
    if(k==="hook"||k==="P39")y+=5;
    if(k==="closet"||k==="entry")y+=30;
    if(k==="shelf"||k==="P41")x+=7;
    if(k==="window")y-=3;
    if(k==="light")x-=2;
    if(k==="mat")y+=13;
    if(k==="movable_02")x+=29;
    if(k==="iron")x+=22;
    if(k==="angle")x+=30;
    if(k==="contest_03")y+=28;
    if(k==="signal_01")y+=7;
    if(t.id.startsWith("G8.")){
      y=Y(t.y);x=X(t.x);
      rect(x-2,y-16,4,17,"#573639");rect(x-12,y-20,24,11,"#573639");rect(x-11,y-19,22,9,"#ffc568");
      line(point(x-5,y-15),point(x+6,y-15),"#674135",2);
      line(point(x+2,y-18),point(x+6,y-15),"#674135",2);
      hits.push({x,y,r:13,h:23,id:t.id});return;
    }
    const suffix=status(d,t);
    const id=frames[t.id+"."+suffix]?t.id+"."+suffix:t.id;
    const f=frames[id];
    if(!f)return;
    hits.push({x,y,r:f.w*.5+3,h:f.h,id:t.id});
    const grounded=["mat","contest_03","signal_01"].includes(k);
    const z=grounded?-200:y;
    const isSeat=d.sit===t.id||d.rest===k;
    const front=!!frames[id+".front"];
    const z0=isSeat?z-7:z;
    const covers=Math.abs(X(d.owner.x)-x)<f.w/2+7&&Y(d.owner.y)<y&&Y(d.owner.y)>y-f.h+4;
    const alpha=covers&&!grounded&&!isSeat?.48:1;
    layer(z0,()=>{
      ctx.globalAlpha=alpha;
      if(!grounded)shadow(x,y,Math.round(f.w*.75));
      if(k==="iron"&&Math.abs(d.angle)>.01){
        const px=x-22;
        const w=Math.max(9,Math.round(46*Math.cos(d.angle)));
        for(let i=0;i<w;i++){
          const src=images.get(f.file)!;
          ctx.drawImage(src,f.x+Math.floor(f.w*i/w),f.y,1,f.h,px+i,y-f.h-Math.round(i/w*40*Math.sin(d.angle)),1,f.h);
        }
      }else blit(front?id+".back":id,x,y);
      if(k==="window")blit("OBJ7.W001.pattern",x+13+(d.window?Math.round(2*Math.sin(s.now*2)):0),y-5);
      if(k==="mat"&&d.matDry)blit("P40",x+17,y-4);
      if(k==="bowl"&&d.spilled)blit("fx.puddle",x-9,y+7);
      if(k==="entry"){
        let col=-9;
        for(const item of [d.coat==="rack"?"P05":"",d.umbrella==="rack"?"P10":"",d.towelHung?"P40."+d.towel:""]){
          if(item){blit(item,x+col,y-3);col+=16;}
        }
      }
      if(k==="store_01"&&d.mail&&d.letter==="box")blit("SLOT7.W002.linked_01",x+8,y-16);
      if(k==="focus"&&d.scene==="W002"&&d.letter==="neighbor")blit("SLOT7.W002.linked_01",x+(f.hand?.[0]??6)-f.ax,y+(f.hand?.[1]??27)-f.ay);
      if(k==="movable_02"){
        ctx.globalAlpha=.48;
        blit(t.id+".overlay",x,y-22,d.slide*Math.PI/180,1,17,17);
        ctx.globalAlpha=alpha;
      }
      if(k==="crate"&&d.crate&&d.hard.place==="crate")blit("SLOT7.S6-001.ball",x,y-13);
      if(k==="net"&&d.hard.place==="net")blit("SLOT7.S6-001.ball",x,y-4);
      if(k==="P41"&&d.displayBook)blit("book",x,y-13);
      if(k==="P36"&&d.lid&&d.pad)blit("P36.pad",x-11,y-1);
      if(k==="signal_01"&&!d.prints)blit("SLOT7.W005.linked_01"+(Math.sin(s.now*2)>0?".flip":""),x+3,y-3);
      ctx.globalAlpha=1;
    });
    if(front)layer(z+.3,()=>{
      ctx.globalAlpha=alpha;
      if(k!=="iron"||Math.abs(d.angle)<=.01)blit(id+".front",x,y);
      if((k==="hook"&&!d.drip||k==="P39")&&d.leash==="hook")blit("SLOT7.W001.hook_item",x,y+(d.drip?-4:18));
      ctx.globalAlpha=1;
    });
    if(isSeat)return {x:x+(f.seat?.[0]??f.ax)-f.ax,y:y+(f.seat?.[1]??f.ay-8)-f.ay,z};
  }
  const movement:Record<string,{age:number;moving:boolean;dir:number;pose:string;transition:string}>={};
  function actor(s:Simulation,name:"owner"|"dog"|"cat",x:number,y:number,z:number,dir:number,moving:boolean,pose:string,zoom=1){
    const d=s.d;
    const prev=movement[name];
    if(!prev||prev.moving!==moving||prev.dir!==dir||prev.pose!==pose){
      const transition=prev?.pose==="sit"&&name==="owner"&&!pose?"rise":
        prev?.pose==="sleep"&&name==="dog"&&!pose?"wake":
        prev?.dir!==dir&&!moving&&prev?"turn":moving?"start":prev?.moving?"stop":"";
      movement[name]={age:s.now,moving,dir,pose,transition};
    }
    const age=zoom===3&&pose==="attack"?(name==="dog"?d.attackAge:d.catAge-55)/60:
      zoom===3&&pose==="dodge"?(25-d.evade)/60:s.now-movement[name].age;
    const transition=movement[name].transition;
    const duration=transition==="rise"?.46:transition==="wake"?.88:.2;
    const gesture=pose||(transition&&age<duration?transition:moving?"walk":"idle");
    const key=name+"."+gesture;
    const heading=compass[dir];
    const clip=[key+"."+heading,key+"."+(dir>4?"W":"E"),key,name+".idle."+heading].find(id=>clips[id])!;
    const id=frameAt(clip,age);
    const f=frames[id];
    if(name==="dog"&&pose==="drink"&&s.action&&f.nose){
      const b=s.action.t,bowl=frames[b.id];
      const socket=s.action.c.sub==="eat"?bowl.food!:bowl.water!;
      // Keep the planted feet still through the approach and let the last
      // two pixels of head travel meet the rim on the tongue-down frames.
      const t=clamp(age/.22,0,1);
      x=Math.round(x+(X(b.x)+socket[0]-bowl.ax-(f.nose[0]-f.ax)-x)*t);
      y=Math.round(y+(Y(b.y)+socket[1]-bowl.ay-(f.nose[1]-f.ay)-y)*t);
    }
    layer(z,()=>{
      shadow(x,y,name==="owner"?14:22);
      blit(id,x,y,0,zoom);
      for(const suit of outfit(d,name))if(suit)blit(id+"."+suit,x,y,0,zoom);
    });
    const anchor=name==="owner"?f.hand:f.ring;
    return point(x+((anchor?.[0]??f.ax)-f.ax)*zoom,y+((anchor?.[1]??f.ay)-f.ay)*zoom);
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
    const travel=key?(name==="dog"?.49:.29):name==="dog"?.48:.23;
    const t=clamp((age-delay)/travel,0,1);
    const f=t*t*(3-2*t);
    prev.offset=point(prev.from.x+(end.x-prev.from.x)*f,prev.from.y+(end.y-prev.from.y)*f);
    // Keep the body above the back panel and behind the near rim until
    // the feet cross the lip. Camera changes must not affect the order.
    const y=feet.y+prev.offset.y;
    const z=seat||t<1?Math.max(y,oy+prev.row+.15):y;
    return {x:feet.x+prev.offset.x,y,z,age};
  }
  function paint(s:Simulation){
    const d=s.d;
    m=scale(d);
    const home=d.scene==="W001";
    n=home?34:m;
    const z=d.round?1:Math.max(1,(home?1:1.33)*s.zoom);
    plane.scale.set(z);
    plane.position.set(Math.round(W*(1-z)/2),Math.round(H*(1-z)/2));
    const pan=clamp((z-1)*3,0,1);
    ox=Math.round(W/2-(home?4+(d.owner.x-4)*pan:d.owner.x)*m);
    oy=Math.round(H*.5+(home?3.29+(d.owner.y-3.29)*pan:d.owner.y)*n);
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
    const filling=a?.t.key==="bowl"&&(c?.verb==="water_use"||c?.sub==="add");
    const t=filling&&a?clamp(Math.min(a.frame/12,(a.end-a.frame)/10),0,1):0;
    const feet=point(X(d.owner.x),Y(d.owner.y));
    const body=support(s,"owner",d.sit,feet,seated&&{...seated,y:seated.y+10});
    const x=body.x+(filling?(X(a.t.x)+(c?.sub==="add"?25:20)-body.x)*t:0);
    const y=body.y+(filling?(Y(a.t.y)-7-body.y)*t:0);
    const hand=actor(s,"owner",x,y,filling?y:body.z,filling?6:d.owner.dir,s.ownerMove,d.sit?"sit":s.ownerPose==="rise"?"rise":actionPose(s));
    const held=[d.book&&c?.verb!=="read_evidence"?"book.open":"",d.letter==="hand"?"SLOT7.W002.linked_01":"",
      d.coat==="hand"?"P05":"",d.umbrella==="worn"?"P10.open":d.umbrella==="hand"?"P10":"",
      d.chalk?"chalk":"",d.hard.place==="carried"?"SLOT7.S6-001.ball":"",
      d.foam.place==="carried"?"SLOT7.S6-001.foam":"",d.heldBox?"OBJ7.S6-001.crate":""];
    layer(y+.75,()=>{
      if(d.leash==="waist"&&c?.verb!=="tether")blit("P26.loop",x+(d.owner.dir>4?5:-5),y-(a||d.sit?5:9));
      let i=0;
      for(const item of held)if(item){blit(item,hand.x-i*12,hand.y+(item==="P10.open"?0:6));i++;}
    });
    // Use one pose clock per participant. Repainting the street copy behind
    // the bout would restart both attack clips on every animation frame.
    if(s.dogHere&&!d.round){
      const {x:dx,y:dy,z:dogZ,age}=support(s,"dog",d.rest,point(X(d.dog.x),Y(d.dog.y)),resting&&{...resting,y:resting.y+5});
      const dogPose=drinking?"drink":a?.t.key==="P22"&&c?.verb==="care"?"idle":d.rest&&age<.49?"lie":d.sleep?"sleep":d.rest?"lie":s.dogPose||(
        c?.verb==="tether"?"chin":c?.sub==="drink"||c?.sub==="eat"?"drink":
        c?.verb==="care"&&a?.t.key==="mat"?"paw":d.quietUntil>d.clock||d.waiting?"sit":"");
      const ring=actor(s,"dog",dx,dy,drinking&&a?Y(a.t.y)+.15:dogZ,d.dog.dir,s.dogMove,dogPose);
      hits.push({x:dx,y:dy,r:16,h:23,id:"P22"});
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
      for(const p of d.waste)blit(p.solid?"fx.waste":"fx.puddle",X(p.x),Y(p.y));
    }
    if(d.scene==="S6-001")for(const b of [d.hard,d.foam])if(b.place==="ground"){
      const x=X(b.x),y=Y(b.y);
      shadow(x,y,8);
      layer(y+(b.z>1.2?60:0),()=>blit("SLOT7.S6-001."+(b===d.foam?"foam":"ball"),x,y-4-b.z*m,b.spin,1,4,4));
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
    if(h>=19||h<6)rect(0,0,W,H,d.scene==="W001"&&d.lamp?"#46275842":"#22265380");
    if(d.round){
      stack=[];rect(0,0,W,H,"#33253cce");
      tiled("grass",0,188,W,164);tiled("dirt",0,201,W,52);
      for(let i=0;i<8;i++)blit("prop.tree",i*80-17,192);
      const left=d.dogX<d.catX;
      actor(s,"dog",d.dogX*64,230-dogHeight(d)*40,225,left?2:6,s.dogMove,
        d.attack?"attack":d.evade?"dodge":s.keys.has("Space")||s.keys.has("KeyS")?"lie":"",3);
      actor(s,"cat",d.catX*64,230,225,left?6:2,s.catMove,d.catAge>54&&d.catAge<84?"attack":"",3);
      for(const l of stack)l.paint();
      rect(28,34,134,7,"#5c3641");rect(W-162,34,134,7,"#5c3641");
      rect(28,34,d.dogHp*1.34,7,"#ef9b50");rect(W-28-d.catHp*1.34,34,d.catHp*1.34,7,"#b0b861");
    }
    source.update();app.render();
  }
  return {draw:paint,hit:(px:number,py:number)=>{
    const bounds=app.canvas.getBoundingClientRect();
    const x=((px-bounds.left)*W/bounds.width-plane.x)/plane.scale.x;
    const y=((py-bounds.top)*H/bounds.height-plane.y)/plane.scale.y;
    const hit=hits.filter(h=>Math.abs(x-h.x)<h.r&&y<=h.y+4&&y>h.y-h.h)
      .sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x))[0];
    return hit?.id??point((x-ox)/m,(oy-y)/n);
  },dispose:()=>{app.destroy({removeView:true},{children:true});texture.destroy(true);}};
}
