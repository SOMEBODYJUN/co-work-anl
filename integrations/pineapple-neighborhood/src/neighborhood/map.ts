import { Floor, distance, point, polygon, type Point } from "../world/paths";
import { sources, type Source } from "./catalog";
import type { State } from "./state";

export type Target = Source & {
  at:Point; key:string; exit?:string; index?:number; held?:boolean;
};
export const sameDog = (d:State) => !d.homeAlone && !d.waiting && d.area!=="hard";
export const nest = (d:State) => point(d.nestMoved?1.87:1.2,5.02);
export const bowl = (d:State) => d.bowlMoved?point(2.9,1.54):point(2.9,5.44);
export const seat = (d:State) => point(d.sofaMoved?6.83:6.2,4.45);
const box = (l:number,b:number,r:number,t:number) => polygon([l,b],[l,t],[r,t],[r,b]);
export const posts=[6,12.45,21];
export const roots=[[3.85,8.1],[8,5.6],[14.4,8.6],[22.45,4],[28.4,9]];
export const limits = {
  W001:[.28,.28,7.72,6.12], W002:[.28,.28,38.72,15.72], W004:[.28,.28,31.72,21.72],
  W005:[.28,.28,38.72,25.72], "S6-001":[-2.72,-3.7,24.72,-.28],
};
// Physical clearances are added once here. Use the same floor for body sweeps,
// walking routes, free dog paths, and the retained bends of the leash.
export function navigation(d:State) {
  const [l,b,r,t]=limits[d.scene];
  const bounds=box(l,b,r,t);
  switch(d.scene) {
    case "W001":{
      const s=seat(d),n=nest(d),a=bowl(d);
      return new Floor(bounds,box(4,.27,6.08,.93),box(7.06,2.12,7.8,3.85),
        box(s.x-1.04,4.17,s.x+1.04,5.62),box(n.x-.67,4.88,n.x+.67,6.04),
        // The white tray has rounded front corners. A shoe beside the
        // spout can occupy the notch, never the water or food compartment.
        polygon([a.x-.38,a.y-.04],[a.x-.38,a.y+.5],[a.x+.38,a.y+.5],
          [a.x+.38,a.y-.04],[a.x+.23,a.y-.15],[a.x-.23,a.y-.15]),
        box(.26,4.88,.53,5.46),
        ...(d.house?[box(5.98,.28,7.62,1.85)]:[]),
        ...(d.travelOpen?[box(.26,3.46,1.88,4.63)]:[]));
    }
    case "W002": return new Floor(bounds,box(3.63,6.74,5.35,7.91),box(17.47,6.78,19.54,7.4));
    case "W004": return new Floor(bounds,
      ...posts.map(x=>box(x-.56,5.48,x+.56,6.56)),box(17.43,6.72,19.57,7.93),
      box(10.23,8.12,12.81,8.67),box(3.58+(d.planter?.8:0),6.75,5.42+(d.planter?.8:0),7.85),
      box(d.cart-.83,8.17,d.cart+.83,9.36));
    case "W005": return new Floor(bounds, ...roots.map(([x,y])=>box(x-.68,y-.56,x+.68,y+.61)),
      box(10.48,8.12,12.56,9.26));
    case "S6-001":
      if (d.area==="hard") return new Floor(box(.28,.28,13.74,15.72),
        ...(d.heldBox?[]:[box(d.boxX-.72,1.73,d.boxX+.72,2.87)]),
        box(8.72,10.67,10.89,11.38),box(8.24,13.74,11.76,14.48),
        box(12.98,14.36,13.9,15.61),box(1.39,11.78,2.61,12.48));
      if (d.area==="lock") return new Floor(box(17.55,.27,18.83,1.73));
      if (d.area==="soft") return new Floor(box(16.77,2.28,20.74,12.72));
      // The waiting bench opens to the sidewalk only. No graph edge to hard play.
      return new Floor(polygon([l,b],[l,t],[14.34,t],[14.34,3.74],[15.73,3.74],[15.73,t],[r,t],[r,b]));
  }
}

export const edges=[
  ["OBJ7.W001.front","W001","W002",2,.45,3,.45],
  ["OBJ7.W001.side","W001","W004",.43,3,3,.45],
  ["OBJ7.W002.door_03","W002","W004",18.5,6.55,6.5,.45],
  ["G8.W004.3","W004","W005",10,.45,10,.45],
  ["G8.W004.4","W004","S6-001",13.5,.45,1,-1.8],
  ["G8.W005.5","W005","S6-001",17,.45,2,-1.8],
] as const;
function create(id:string,title:string,x:number,y:number,verbs:string[],dx=0,dy=-.47):Target {
  return {id,title,x,y,verbs,at:point(x+dx,y+dy),key:id.split(".").at(-1)!,actionIds:[]};
}
export function targets(d:State) {
  const out:Target[]=[];
  for(const entry of sources[d.scene]) {
    const {id,title,x,y,verbs}=entry;
    const o=create(id,title,x,y,verbs);
    o.actionIds=entry.actionIds;
    const place=(p:Point,dx=0,dy=-.47)=>Object.assign(o,{...point(p.x,p.y),at:point(p.x+dx,p.y+dy)});
    if (d.scene==="W001") {
      // The outside steps are centred on the inset door. Both the low
      // latch and the indoor landing must be within one step of the sill.
      if(o.key==="front")place(o,.663,.99);
      if(o.key==="closet")place(o,-.76,.93);
      if(o.key==="entry")place(o,-.32,.96);
      if(o.key==="side") place(o,.44,0);
      if(o.key==="mat") place(o,-.72,-.04);
      if(o.key==="hook"||o.key==="hook_item")place(point(3.5,o.y),0,1.42);
      if(o.key==="light")place(o,.33,-.2);
      if(o.key==="shelf") place(o,-.51,0);
      if(o.key==="sofa") place(seat(d));
      if(o.key==="nest") place(nest(d),0,-.34);
      if(o.key==="bowl") place(bowl(d),.64,-.48);
      if(o.key==="hook_item"&&d.leash!=="hook"){place(d.owner,0,0);o.held=true;}
    }
    if (d.scene==="W002") {
      if (o.key==="movable_02") place(o,0,.5);
      if (o.key==="focus"&&d.declineUntil>d.clock) continue;
      if (o.key==="focus") place(o,-.96,-.08);
      if(o.key==="linked_01"){
        if (d.letter==="neighbor"&&d.declineUntil>d.clock) continue;
        if (d.letter==="box"&&!d.mail) continue;
        if(d.letter==="hand"){place(d.owner,0,0);o.held=true;}
        else if(d.letter==="neighbor")place(point(25.5,8.4),-.96,-.08);
        else place(point(4.5,7),0,-.5);
      }
    }
    if (d.scene==="W004") {
      if(o.key==="movable_01") place(point(d.planter?5.3:4.5,7));
      if(o.key==="optics_02") place(o,d.owner.x>o.x?.86:-.86,-1.27);
      if(o.key==="focus") place(point(d.cart,8.4));
    }
    if(d.scene==="W005") {
      if(o.key==="focus"){
        if(d.retreatUntil>d.clock)continue;
        place(d.cat,-1.25,-.12);
      }
      if(o.key==="signal_01")place(o,-.88,-.08);
    }
    if (d.scene==="S6-001"){
      const hard=["iron","angle","arch","net","crate","chalk","ball"].includes(o.key);
      if(hard&&d.area!=="hard"||["foam","soft"].includes(o.key)&&d.area!=="soft") continue;
      if(o.key==="rest"&&d.area!=="street"||o.key==="door"&&!(["hard","street"].includes(d.area)))continue;
      if(o.key==="airlock"&&d.area==="hard")continue;
      if(o.key==="airlock"&&d.area==="lock")place(point(18.2,1),0,d.owner.y<1?-.2:.2);
      if(o.key==="airlock"&&d.area==="soft")place(point(18.4,2),0,.49);
      if(o.key==="door"&&d.area==="hard")place(o,0,.48);
      if(o.key==="iron")place(o,-.47,0);
      if(o.key==="angle")place(o,.5,-.48);
      if(o.key==="net")place(o,-.71,0);
      if(o.key==="soft")place(o,-.48,0);
      if(o.key==="crate"){place(d.heldBox?d.owner:point(d.boxX,2),0,d.heldBox?0:-.48);o.held=d.heldBox;}
      if(o.key==="ball"||o.key==="foam") {
        const ball=o.key==="ball"?d.hard:d.foam;
        if(ball.place!=="ground"&&ball.place!=="carried")continue;
        o.held=ball.place==="carried";
        place(o.held?d.owner:ball,0,0);
      }
    }
    out.push(o);
  }
  if(d.scene==="W001"){
    if(d.house)out.push(create("P36","舷窗狗屋",6.8,1.6,["open_close","care","sit_rest","pick_place"],0,.45));
    if(d.travelOpen)out.push(create("P42","折檐旅行屋",1.1,3.62,["sit_rest","pick_place"],0,-.38));
    if(d.display)out.push(create("P41","两层陈列柜",7.46,4,["store_take"],-.57,0));
    if(d.drip)out.push(create("P39","三钩长架",3.5,.18,["store_take"],0,1.42));
  }
  if(d.scene==="W005") d.waste.forEach((p,index)=>out.push({...create("waste."+index,p.solid?"便便":"水迹",p.x,p.y,["cleanup"],-.72,0),index}));
  if(d.scene==="S6-001"&&d.area==="street")
    out.push(create("P.foamRack","缓滚借球架",17,0,["store_take"]));
  for(const [id,a,b,x1,y1,x2,y2] of edges) {
    if((a!==d.scene&&b!==d.scene)||d.area!=="street") continue;
    const exit=d.scene===a?b:a;
    let o=out.find(t=>t.id===id);
    if(!o){
      const original=sources[a].find(t=>t.id===id);
      o=create(id,original?.title??(exit==="W004"?"拱廊街口":exit==="W005"?"银杏小径":"皮球院街口"),
        d.scene===a?x1:x2,d.scene===a?y1:y2,original?.verbs??["traverse"],0,0);
      // The opposite face of a door is still the same latch. Keep its
      // action ID so the first tap after crossing closes it behind you.
      if(original)o.actionIds=original.actionIds;
      out.push(o);
    }
    o.exit=exit;
  }
  if(sameDog(d))out.push(create("P22","菠萝",d.dog.x,d.dog.y,["care","tether","recall"],0,0));
  return out;
}
// One optional wayfinding cue for a destination beyond the camera. It points
// at a live target and uses the same walking route as a click on the object.
export function landmark(d:State,list:Target[]) {
  const pick=(key:string)=>list.find(t=>t.key===key);
  const exit=(scene:string)=>list.find(t=>t.exit===scene);
  switch(d.scene){
    case "W001":return;
    case "W002":
      if(d.letter==="hand")return pick("store_01");
      if(d.letter==="neighbor"&&d.declineUntil<=d.clock)return pick("focus");
      return pick("door_03");
    case "W004":return d.readWall?exit("W001"):!d.fish?pick("optics_02"):exit(d.prints?"S6-001":"W005");
    case "W005":
      if(d.waste.length&&d.bags)return list.find(t=>t.index!==undefined);
      if(d.retreatUntil>d.clock||d.contests)return exit("S6-001");
      if(d.familiar)return pick("contest_03");
      return pick(d.prints?"focus":"signal_01");
    case "S6-001":
      if(d.area==="hard"){
        if(d.streetGate)return pick("door");
        if(!d.pinned)return pick("iron");
        if(d.hard.place==="ground")return pick("ball");
        if(d.hard.place==="net")return pick("net");
        if(d.hard.place==="carried")return pick(d.impacts?"crate":"angle");
        if(d.chalk)return pick("chalk");
        return pick(d.impacts?"door":"crate");
      }
      if(d.area==="soft")return pick(d.air!=="closed"?"airlock":d.foam.place==="ground"?"foam":"soft");
      if(d.area==="lock"||d.air!=="closed")return pick("airlock");
      if(d.streetGate||d.waiting&&!d.impacts)return pick("door");
      if(d.waiting)return pick("rest");
      if(d.foam.place==="carried")return pick(d.last==="P.foamRack.store_take"?"airlock":"foamRack");
      if(d.impacts)return d.last==="P.foamRack.store_take"?exit("W004"):pick("foamRack");
      return pick(d.homeAlone?"door":"rest");
  }
}
export function near(f:Floor,d:State,o:Target) {
  const p=o.index===undefined?o.at:o;
  const reach=o.key==="P22"?1.18:o.key==="bowl"?1.12:o.key==="ball"||o.key==="foam"?.86:.83;
  if(distance(d.owner,p)>=reach)return false;
  if(f.visible(d.owner,p))return true;
  // A hand can reach over the last strip of a padded collision hull. Do not
  // move the ball or require the centre of the shoe to occupy that strip.
  const side=stand(f,o);
  return !!side&&distance(d.owner,side)<.7&&f.visible(d.owner,side);
}
export function stand(f:Floor,t:Target) {
  // The shoe must stay beside the ball or the scoop. At a curb or a tree use
  // the other shoulder before falling back to the closest reachable point.
  if(!t.held&&(t.index!==undefined||t.key==="ball"||t.key==="foam")){
    const reach=t.index!==undefined?.72:.46;
    for(const side of [-1,1]) {
      const p=point(t.x+side*reach,t.y);
      if(f.contains(p)&&(!f.contains(t)||f.visible(p,t)))return p;
    }
  }
  if(f.contains(t.at))return t.at;
  for(const radius of [.18,.29,.42,.56,.69,.8]){
    for(let i=0;i<16;i++){
      const p=point(t.at.x+radius*Math.sin(i*Math.PI/8),t.at.y+radius*Math.cos(i*Math.PI/8));
      if(f.contains(p))return p;
    }
  }
}
