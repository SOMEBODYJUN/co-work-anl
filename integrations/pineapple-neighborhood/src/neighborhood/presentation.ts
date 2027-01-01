// Source-image anchors are measured in pixels. The simulation uses metres;
// only this boundary converts them, so camera zoom cannot change a contact.
import atlas from "../assets/neighborhood/atlas.json";
import { point, type Point } from "../world/paths";
import type { Simulation } from "./simulation";
import type { State } from "./state";

export type Anchor=[number,number];
export type Frame={file:string;x:number;y:number;w:number;h:number;ax:number;ay:number;
  worldScale?:number;offset?:Anchor;hand?:Anchor;ring?:Anchor;paw?:Anchor;seat?:Anchor;
  head?:Anchor;nose?:Anchor;water?:Anchor;food?:Anchor;opening?:Anchor;toolTip?:Anchor;
  palm?:Anchor;clip?:Anchor;tongue?:Anchor;tool?:string};
export type Clip={frames:string[];ms:number[];loop:boolean};
export type ScenePlate={file:string;layer:"background"|"foreground";asset?:string;worldBounds: [number,number,number,number];
  when?:"day"|"night";sourceRect?:[number,number,number,number];floorRect?:[number,number,number,number];floorBounds?:[number,number,number,number]};
type Contact={contactMs?:number;anchor?:string;toolAlreadyIncluded?:boolean};
type Atlas={version:number;frames:Record<string,Frame>;clips:Record<string,Clip>;
  scenes?:Record<string,ScenePlate[]>;contacts?:Record<string,Contact>};
export const art=atlas as unknown as Atlas;
export const frames=art.frames;
export const clips=art.clips;
export const PROJECTION=.74;
export const unit=(f:Frame)=>f.worldScale??1/42;
export function frameAt(id:string,age:number){
  const c=clips[id];if(!c)return id;
  const length=c.ms.reduce((a,b)=>a+b,0);
  let elapsed=c.loop?Math.max(0,age*1000)%length:Math.min(Math.max(0,age*1000),length-1);
  for(let i=0;i<c.frames.length;i++){elapsed-=c.ms[i];if(elapsed<0)return c.frames[i];}
  return c.frames.at(-1)!;
}
export function clipFor(actor:string,pose:string,heading:string){
  const cardinal=heading.length===2?(heading.includes("N")?"N":"S"):heading;
  return [actor+"."+pose+"."+heading,actor+"."+pose+"."+cardinal,actor+"."+pose,actor+".idle."+heading]
    .find(key=>!!clips[key])??actor+"."+heading+".0";
}
export function frameFor(id:string,name:string,d?:State){
  if(!d)return id;
  const suits=name==="owner"?[d.jersey?"P01":d.homewear?"home":"",d.coat==="worn"?"P05":""]:
    name==="dog"?[d.harness?"P24":"",d.dogCoat?"P19":""]:[];
  const worn=suits.filter(Boolean),joint=id+"."+worn.join(".");
  if(worn.length&&frames[joint])return joint;
  const outer=[...worn].reverse().find(suit=>!!frames[id+"."+suit]);
  return outer?id+"."+outer:id;
}
export function sourceAnchor(f:Frame,key:string):Anchor {
  const a=(f as unknown as Record<string,unknown>)[key];
  return Array.isArray(a)&&a.length===2?a as Anchor:[f.ax,f.ay];
}
function anchor(f:Frame,key:string):Point {
  const a=sourceAnchor(f,key);return point((a[0]-f.ax)*unit(f),(a[1]-f.ay)*unit(f));
}
// Feet of the dog relative to the feet of the owner, with the palm meeting
// the collar (or paw for drying). Both side views are authored, never flipped.
export function contactOffset(gesture:"clip"|"release"|"wipe"|"pet",side:1|-1,state?:State):Point {
  const heading=side===1?"E":"W";
  const ownerClip=clipFor("owner",gesture,heading), dogClip=clipFor("dog",gesture==="wipe"?"paw":"chin",side===1?"W":"E");
  const c=clips[ownerClip];
  const ms=art.contacts?.[ownerClip]?.contactMs??(c?c.ms.reduce((a,b)=>a+b,0)*.52:350);
  const dogMs=art.contacts?.[dogClip]?.contactMs??ms;
  const o=frames[frameFor(frameAt(ownerClip,ms/1000),"owner",state)],d=frames[frameFor(frameAt(dogClip,dogMs/1000),"dog",state)];
  if(!o||!d)return point(side*.67,.02);
  const palm=anchor(o,art.contacts?.[ownerClip]?.anchor??"hand"),ring=anchor(d,gesture==="wipe"?"paw":gesture==="pet"?"head":"ring");
  return point(palm.x-ring.x,(ring.y-palm.y)/PROJECTION);
}
// Offset of an actor's feet from the prop's authored origin. A tongue meets
// the water surface and a bottle lip meets the bowl, instead of sliding an
// entire dog across the picture to compensate for an unrelated stand point.
export function propContactOffset(actor:"owner"|"dog",pose:string,heading:string,id:string,
  targetAnchor:string,state?:State):Point|undefined {
  if(state?.scene==="W002"&&id.startsWith("OBJ7.W001.front"))id=id.replace("OBJ7.W001.front","prop.frontgate");
  if(state?.scene==="W004"&&id.startsWith("OBJ7.W001.side"))id=id.replace("OBJ7.W001.side","prop.backgate");
  const key=clipFor(actor,pose,heading),contact=art.contacts?.[key];
  const f=frames[frameFor(frameAt(key,(contact?.contactMs??300)/1000),actor,state)],target=frames[id];
  if(!f||!target)return;
  const active=anchor(f,contact?.anchor??(actor==="dog"?"nose":"hand"));
  const goal=anchor(target,targetAnchor),o=target.offset??[0,0];
  const exterior=state?.scene==="W002"&&id.startsWith("prop.frontgate")||state?.scene==="W004"&&
    (id.startsWith("prop.backgate")||id.startsWith("OBJ7.W002.door_03"));
  return point(o[0]+goal.x-active.x,o[1]+(exterior ? .96 : 0)+(active.y-goal.y)/PROJECTION);
}
export function actionPose(s:Simulation){
  const a=s.action;if(!a)return s.ownerPose;
  if(a.pose)return a.pose;
  const {verb:v,sub}=a.c;
  if(a.t.key==="mat"&&v==="care")return "wipe";
  if(a.t.key==="P22"&&v==="care")return "pet";
  if(v==="tether")return !a.align?"reach":(a.committed?s.d.leash==="waist":s.d.leash==="clipped")?"release":"clip";
  if(a.t.key==="P36"&&v==="care")return "pad";
  if(a.t.key==="linked_01"&&v==="pick_place")return "letter";
  if(v==="care"&&sub==="add")return "feed";
  if(v==="water_use")return "pour";
  if(sub==="drink"||sub==="eat")return "idle";
  if(v==="practice")return sub==="pickup"||sub==="put"||a.t.key==="foam"||a.t.key==="soft"?"crouch":"kick";
  if(v==="push_pull")return "push";
  if(v==="cleanup")return "cleanup";
  if(v==="read_evidence")return "read";
  if(v==="traverse")return "walk";
  if(v==="open_close")return a.t.key==="window"||a.t.key==="light"?"reach":a.t.key==="P36"?"crouch":"handle";
  if(v==="store_take"&&["hook","entry","P39","closet","shelf"].includes(a.t.key))return "handle";
  if(v==="inspect"||v==="observe")return "idle";
  if(v==="pick_place"||v==="care"||v==="sit_rest")return "crouch";
  return "reach";
}
