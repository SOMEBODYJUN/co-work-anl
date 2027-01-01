import { distance, point, type Point } from "../world/paths";
import { facing, handCount, rain, vector, type Ball, type State } from "./state";
import type { Target } from "./map";

export const moving = (b:Ball) => b.place==="ground"&&(b.z>0||Math.hypot(b.vx,b.vy)>.018);
export const swing = (d:State) => Math.abs(d.angular)>.01||Math.abs(d.angle)>.01;
export const inSweep = (p:Point) => p.x>8.18&&p.x<11.5&&Math.abs(p.y-11)<2.4;
export const settled = (d:State) => d.pinned&&!swing(d)&&d.hard.place==="crate"&&!d.streetGate;
export function ensure(ok:unknown,message:string):asserts ok {
  if(!ok)throw new RangeError(message);
}
export function rack(d:State) {
  ensure(settled(d),"先收好硬球、锁上底销并关街侧门");
  if (d.foam.place==="rack"){
    ensure(handCount(d)<2,"先空出一只手");
    d.foam.place="carried";
    return "从架上借出一颗软球，走右边双门";
  }
  ensure(d.foam.place==="carried","先回院把软球拿回来");
  d.foam.place="rack";
  return "软球归架";
}
export function airlock(d:State,v:string,side:string) {
  const next=d.area==="street"?"outer":d.area==="soft"?"inner":side==="inner"?"inner":"outer";
  ensure(settled(d),"硬球未归箱、街门未关或底销未锁");
  if(v==="open_close"){
    if(d.air===next){
      d.air="closed";
      return "人、爪、绳都离开门槛，落闩";
    }
    ensure(d.air==="closed","另一道门还开着，先合上它");
    d.air=next;
    return next==="outer"?"外扇已开，内扇保持关闭":"内扇已开，外扇保持关闭";
  }
  ensure(d.air!=="closed","先开这一侧的门");
  ensure(d.foam.place!=="ground","先拾起缓滚区的软球");
  const solo=d.waiting||d.homeAlone;
  ensure(solo||d.leash==="clipped"&&distance(d.owner,d.dog)<1.45,"贴身扣好绳，再依次过门");
  const north=d.area==="street"||d.area==="lock"&&d.air==="inner";
  ensure(d.area==="lock"||d.air===(north?"outer":"inner"),"请从已打开的这侧过门");
  if(d.area==="street"||d.area==="soft")d.area="lock";
  else d.area=north?"soft":"street";
  // Keep the two feet off both sills. The entry half of the vestibule also
  // tells a returning player which latch comes next, even after reloading.
  const [x,y]=d.area==="lock"?[18.2,north?.8:1.2]:d.area==="soft"?[18.4,3.12]:[18,-1.1];
  const dir=north?0:4;
  Object.assign(d.owner,{x,y,dir});
  if(!solo)Object.assign(d.dog,{x:x-.55,y:y+(north?.24:-.24),dir});
  return d.area==="lock"?"停在两扇之间，合上身后的门":"已离槛，别忘了合上门";
}
function wall(d:State,b:Ball,axis:"x"|"y",value:number) {
  const damp=rain(d)?.56:.8;
  if(axis==="x"){ b.x=value; b.vx*=-damp; } else { b.y=value;b.vy*=-damp; }
  if((axis==="x"&&b.x<1&&b.y>12.8)||(axis==="y"&&b.y>15&&b.x<3.2)){
    d.wallX=b.x;
    d.wallY=b.y;
    d.impacts++;
    d.bankMask|=axis==="x"?1:2;
  }
}
function hitGate(d:State,b:Ball,x:number,y:number) {
  const ux=Math.cos(d.angle),uy=Math.sin(d.angle);
  const t=(b.x-9)*ux+(b.y-11)*uy;
  const gap=(b.y-11)*ux-(b.x-9)*uy;
  if(t<-.12||t>1.72||Math.abs(gap)>.19)return;
  const sign=(y-11)*ux-(x-9)*uy>=0?1:-1;
  const relative=b.vy*ux-b.vx*uy-d.angular*t;
  if(relative*sign>=0)return;
  b.x=9+t*ux-sign*.193*uy;
  b.y=11+t*uy+sign*.193*ux;
  b.vx+=1.65*relative*uy;
  b.vy-=1.65*relative*ux;
  if(!d.pinned)d.angular+=Math.max(-4,Math.min(4,relative*t*.46));
}
function hardStep(d:State,b:Ball,dt:number,x:number,y:number){
  b.vz-=9.81*dt;
  b.z+=b.vz*dt;
  if(b.z<=0){ b.z=0;b.vz=b.vz<-.7?-.44*b.vz:0; }
  if(b.x<.12||b.x>13.88)wall(d,b,"x",b.x<.12?.12:13.88);
  if(b.y<.12||b.y>15.88)wall(d,b,"y",b.y<.12?.12:15.88);
  if(b.z<1.3)hitGate(d,b,x,y);
  if((y-14)*(b.y-14)<=0&&y!==b.y&&Math.abs(b.x-10)<1.62){
    if(b.z>1.14)d.over++;
    else if(Math.abs(b.x-10)<.355&&b.z<.48)d.arch++;
    else {
      b.y=y<14?13.87:14.13;
      b.vy*=-.73;
      b.vx+=Math.sign(b.x-10)*.45;
      d.rim++;
    }
  }
  if(b.z<1.45&&b.x>=13.15&&b.y>=14.44&&b.y<=15.56) {
    Object.assign(b,{x:13.51,y:15,z:0,vx:0,vy:0,vz:0,place:"net"});
    d.netPulled=false;
    d.netted++;
  }
  // Closed crate and its actual moved position are solid even during a miss.
  if(!d.heldBox&&b.z<.62&&Math.abs(b.x-d.boxX)<.6&&b.y>1.88&&b.y<2.72){
    if(Math.abs(x-d.boxX)>=.6) { b.vx*=-.63;b.x=x; }
    else { b.vy*=-.63;b.y=y; }
  }
}
function softStep(d:State,b:Ball) {
  if(b.x>20.9||b.x<16.7){
    b.x=b.x>20.9?20.9:16.7;
    b.vx*=-.46;
    d.foamPress=.32;
  }
  if(b.y>12.9||b.y<2.1){b.y=b.y>12.9?12.9:2.1;b.vy*=-.46;d.foamPress=.32;}
  if(d.homeAlone||d.waiting||d.leash==="clipped"||d.noseWait>0||d.quietUntil>d.clock)return;
  const dir=vector(d.dog.dir);
  const nose=point(d.dog.x+.45*dir.x,d.dog.y+.45*dir.y);
  if(distance(nose,b)<.2){
    b.vx=.45*dir.x;
    b.vy=.45*dir.y;
    d.nose++;
    d.noseWait=1;
  }
}
export function courtStep(d:State,dt:number) {
  if(d.scene!=="S6-001")return;
  d.foamPress=Math.max(0,d.foamPress-dt);
  d.noseWait=Math.max(0,d.noseWait-dt);
  if(d.push&&!inSweep(d.owner)) {d.angular=d.push;d.push=0;}
  if(!d.pinned){
    d.angular+=(-9*d.angle-2.05*d.angular)*dt;
    d.angle+=d.angular*dt;
    const limit=Math.PI*75/180;
    if(Math.abs(d.angle)>limit){d.angle=Math.sign(d.angle)*limit;d.angular*=-.42;}
    if(!swing(d))d.angle=d.angular=0;
  }
  for(const b of [d.hard,d.foam]){
    if(!moving(b))continue;
    const soft=b===d.foam;
    const {x,y}=b;
    b.x+=b.vx*dt;b.y+=b.vy*dt;
    if(soft)softStep(d,b);
    else hardStep(d,b,dt,x,y);
    const speed=Math.hypot(b.vx,b.vy);
    b.spin=(b.spin+speed*dt/(soft?.1:.12))%(Math.PI*2);
    if(b.z===0&&speed){
      const k=Math.max(0,1-dt*(soft?.082:.93)/speed);
      b.vx*=k;b.vy*=k;
    }
  }
}

export function kick(d:State,aim:Point,power:number,lob=false) {
  const soft=d.area==="soft";
  const b=soft?d.foam:d.hard;
  ensure(d.area==="hard"||soft,"先走进对应练习区");
  ensure(!d.heldBox,"先把箱子放稳");
  if(soft) {
    ensure(settled(d)&&d.air==="closed","硬练停下，双门合拢后再推");
    ensure(d.homeAlone||d.waiting||d.leash!=="clipped","近身 F 解开日常绳，再让它自己决定");
  }else{
    ensure(!d.streetGate,"先关好街侧院门");
    ensure(d.pinned||!inSweep(d.owner),"撤到摆区外再起球");
  }
  ensure(b.place==="carried"||b.place==="ground"&&distance(b,d.owner)<.86,"先把球拿到手里或走到球旁");
  const len=Math.hypot(aim.x,aim.y);
  ensure(len>.01,"先朝向练习方向");
  const x=aim.x/len,y=aim.y/len,v=soft?.6:power;
  d.owner.dir=facing(x,y);
  Object.assign(b,{x:d.owner.x+.24*x,y:d.owner.y+.24*y,z:0,vx:v*x,vy:v*y,vz:soft?0:lob?5.4:.38,place:"ground"});
  if(!soft)d.bankMask=0;
  return soft?"轻推离掌，菠萝也可以只看":"球离脚了，空格停球";
}
export function court(d:State,t:Target,v:string,sub:string,power?:number) {
  const free=handCount(d)<2;
  switch(t.key){
    case "foamRack":return rack(d);
    case "door":{
      ensure(!moving(d.hard)&&!swing(d)&&!d.push,"球或摆门还没停稳");
      ensure(d.hard.place==="crate"&&d.pinned&&!d.heldBox&&!d.chalk,"硬球、箱、粉笔和底销先各归原位");
      ensure(d.foam.place==="rack"&&d.air==="closed","先归还软球，合上双门");
      if(v==="open_close") {
        d.streetGate=!d.streetGate;
        return d.streetGate?"街侧门已开":"街侧门落闩";
      }
      ensure(d.streetGate,"先打开街侧院门");
      ensure(d.homeAlone||d.waiting,"硬场不进犬，请先去等候凳安置菠萝");
      d.area=d.area==="hard"?"street":"hard";
      Object.assign(d.owner,{x:3,y:d.area==="hard"?1.1:-1.1,dir:d.area==="hard"?0:4});
      return d.area==="hard"?"已入硬场，关门再练":"已到外街";
    }
    case "airlock":return airlock(d,v,sub);
    case "rest":
      ensure(!d.homeAlone,"菠萝还在家中");
      ensure(d.leash!=="clipped","先在凳前 F 解绳，再安置");
      ensure(distance(d.dog,t.at)<1.32,"先 Q 招呼到凳前");
      d.waiting=!d.waiting;
      return d.waiting?"菠萝在隔离凳旁候着，回来接它":"菠萝一起走了";
    case "crate":
      if(v==="open_close"){
        ensure(!d.heldBox,"先放稳球箱");
        d.crate=!d.crate;
        return d.crate?"盖翻开了":"箱盖合上";
      }
      if(v==="store_take"){
        ensure(d.crate,"掀开箱盖才摸得到球");
        if(d.hard.place==="crate"){
          ensure(free&&!d.streetGate,"先关街门，空出一只手");
          d.hard.place="carried";
          return "拿到硬球，走到练习处选方向";
        }
        ensure(d.hard.place==="carried","把场上的球捡回来再放");
        d.hard.place="crate";
        return "硬球归箱";
      }
      ensure(!d.crate,"先合上箱盖");
      if(v==="pick_place"){
        ensure(d.hard.place!=="crate"&&handCount(d)===(d.heldBox?2:0),"只可双手抬空箱，先放球");
        if(d.heldBox) {
          ensure(d.owner.y>1&&d.owner.y<1.71&&d.owner.x>=4.2&&d.owner.x<=7,"退到原箱前沿的木线处放稳");
          d.boxX=d.owner.x;
        }
        d.heldBox=!d.heldBox;
        return d.heldBox?"抬稳了，沿原线横移再落箱":"箱脚落地";
      }
      ensure(!d.heldBox,"先松开托住箱底的手");
      d.boxX=d.boxX<5.6?6.25:5;
      return "球箱沿净段滚动，门前仍空着";
    case "net":
      ensure(d.hard.place==="net","兜里还没有球");
      if(v==="push_pull"){d.netPulled=!d.netPulled;return d.netPulled?"收紧侧绳，球落到兜底":"松网，兜底回沉";}
      ensure(free,"先空手");
      d.hard.place="carried";
      d.netPulled=false;
      return "从兜底取回原球";
    case "iron":
      ensure(!moving(d.hard),"先等硬球停下");
      if(v==="open_close"){
        ensure(!swing(d)&&!d.push,"回摆还没停止，退到黄线外");
        d.pinned=!d.pinned;
        return d.pinned?"底销已落槽":"底销已拔，远离摆幅再起球";
      }
      ensure(!d.pinned,"铁门仍被底销固定");
      if(v==="hazard"){
        ensure(!swing(d)&&d.push,"须先给门扇预力，静止时可松手");
        d.push=0;
        return "卸下预力，撤出摆区";
      }
      d.push=sub==="pull"?-3.2:3.2;
      return "松手退到黄线外，门扇才会起摆";
    case "angle":
      if(v==="read_evidence"){
        ensure(d.impacts,"尚无真实碰墙印");
        d.readWall=true;
        return "已记下碰点 "+d.wallX.toFixed(1)+"，"+d.wallY.toFixed(1);
      }
      ensure(d.pinned,"夹角练习先锁底销");
      return kick(d,{x:-.6,y:1},5);
    case "arch":return kick(d,point(sub==="edge"?.8:0,1),5,sub==="over");
    case "chalk":
      if(v==="read_evidence"){
        ensure(d.mark,"先留下自己的落点");
        d.readMark=true;
        return "粉笔点 "+d.markX.toFixed(1)+"，"+d.markY.toFixed(1);
      }
      if(sub==="mark") {
        ensure(d.chalk,"公笔还在槽里");
        d.mark=true;
        d.markX=d.owner.x;d.markY=d.owner.y;
        return "粉笔划在鞋尖前，旧轨迹原封不动";
      }
      ensure(d.chalk||free,"先空出手");
      d.chalk=!d.chalk;
      return d.chalk?"拿到粉笔，按 C 标记脚下":"公笔归槽";
    case "soft":
      if(v==="care"){
        ensure(!d.waiting&&!d.homeAlone&&d.leash!=="clipped"&&d.air==="closed","菠萝须在缓滚区自由落脚，双门关闭");
        ensure(distance(d.dog,t.at)<1.25,"先把菠萝叫近");
        d.quietUntil=d.clock+12;
        d.foamPress=.7;
        return "菠萝靠软边坐看十二秒";
      }
      return kick(d,point(1,.2),.6);
    case "ball":case "foam":{
      const b=t.key==="ball"?d.hard:d.foam;
      if(sub==="pickup"){
        ensure(!moving(b)&&free&&b.place==="ground"&&distance(d.owner,b)<.94,"靠近静止的球，空出一只手");
        b.place="carried";
        return "已拾球";
      }
      if(sub==="put"){
        ensure(b.place==="carried","球不在手里");
        Object.assign(b,{x:d.owner.x,y:d.owner.y,place:"ground",vx:0,vy:0,vz:0,z:0});
        return "球在脚边";
      }
      ensure(power===undefined||Number.isFinite(power)&&power>=4&&power<=10,"请重新蓄力");
      return kick(d,vector(d.owner.dir),power??(sub==="drive"?8:4),sub==="lob");
    }
    default:throw new RangeError("这里没有对应练习");
  }
}
