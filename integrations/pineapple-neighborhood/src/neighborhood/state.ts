import { restoreWorld } from "../world/save";
import { navigation } from "./map";
import { names, type Scene } from "./catalog";

export type Area = "street" | "hard" | "lock" | "soft";
export type Gear = "closet" | "hand" | "worn" | "rack";
type BallPlace = "crate" | "carried" | "ground" | "net" | "rack";
const ball = (place:BallPlace) => ({place, x:0,y:0,z:0,vx:0,vy:0,vz:0, spin:0});
export type Ball = ReturnType<typeof ball>;
export const hour = (d:State) => (d.clock / 600 + 8) % 24;
export const night = (d:State) => hour(d) >= 22 || hour(d) < 6;
export const bedtime = (d:State) => hour(d) >= 21.5 || hour(d) < 6;
export const day = (d:State) => Math.floor((d.clock+4800)/14400)+1;
export const sunrise = (d:State) => (hour(d) < 6 ? 6-hour(d) : 30-hour(d))*600;
export const rain = (d:State) => Math.floor((d.clock+220)/360)%5===1;
export const facing = (x:number,y:number) => ((Math.round(Math.atan2(x,y)*4/Math.PI)+8)%8);
export const vector = (dir:number) => ({x:Math.sin(dir*Math.PI/4),y:Math.cos(dir*Math.PI/4)});
export const compass = ["N","NE","E","SE","S","SW","W","NW"];
export const handCount = (d: State) => Number(d.leash==="clipped")+Number(d.book)+Number(d.letter==="hand")
  +Number(d.coat==="hand")+Number(d.umbrella==="hand")+Number(d.umbrella==="worn")
  +Number(d.hard.place==="carried")+Number(d.foam.place==="carried")+Number(d.chalk)+2*Number(d.heldBox);
export function fresh() {
  return {
    version:1, clock:0, scene:"W001" as Scene, area:"street" as Area,
    owner:{x:3.7,y:2.75,dir:4}, dog:{x:2.8,y:2.75,dir:2}, cat:{x:25.5,y:8.4,dir:6},
    leash:"hook" as "hook"|"waist"|"clipped", homeAlone:false, waiting:false, doorPass:false,
    rest:"", sleep:false, wakeUntil:0, quietUntil:0, sit:"", bark:0, thirst:.22, fatigue:.08,
    toilet:.74, waste:[] as {x:number;y:number;solid:boolean}[], sealed:0, bags:8,
    front:false, side:false, closet:false, window:0, lamp:2, mat:0, matWet:[0,0], matDry:false,
    paws:0, towel:0, towelHung:false, coat:"closet" as Gear, umbrella:"closet" as Gear,
    coatWet:0, umbrellaWet:0, ropeWet:0, homewear:false, jersey:false, harness:false, dogCoat:false, travel:false, travelOpen:false, display:false, displayBook:false, drip:false, bottle:9, water:0, food:0, bag:12,
    consumed:0, eaten:0, drained:0, spilled:0, filled:0, hasBottle:false, hasBag:false,
    nestTurn:false, nestMoved:false, sofaMoved:false, bowlMoved:false, house:false, lid:false, pad:false,
    book:false, page:0, view:0, mail:false, letter:"neighbor" as "neighbor"|"hand"|"box", greeted:false, declineUntil:0,
    slide:-48, slow:false, slowTimer:0, planter:false, cart:25.5, fish:false, prints:false,
    familiar:false, retreatUntil:0, contests:0, catWins:0, dogWins:0, invitation:0, chase:0, contact:0,
    streetGate:false, air:"closed" as "closed"|"outer"|"inner", crate:false, boxX:5, heldBox:false,
    pinned:true, angle:0, angular:0, push:0, hard:ball("crate"), foam:ball("rack"),
    netPulled:false, impacts:0, bankMask:0, wallX:0, wallY:0, arch:0, rim:0, over:0, netted:0,
    chalk:false, mark:false, markX:0,markY:0, readMark:false, readWall:false, foamPress:0, nose:0, noseWait:0,
    round:0, dogHp:0, catHp:0, dogX:0, catX:0, jump:0, attack:0, attackAge:0, catAge:0, evade:0, result:0,
    seen:"", seenAt:0, last:"", serial:0,
  };
}
export type State = ReturnType<typeof fresh>;

// A save contains lasting facts, not pressed keys, timers based on the host clock,
// camera or a replayable action. A contact commits synchronously in one fixed step.
function shape(a: unknown,b: unknown):boolean {
  if (typeof a==="number") return typeof b==="number"&&Number.isFinite(b)&&Math.abs(b)<1e10;
  if (typeof a==="string") return typeof b==="string"&&/^[A-Za-z0-9._-]{0,96}$/.test(b);
  if (typeof a==="boolean") return typeof b==="boolean";
  if (Array.isArray(a)&&Array.isArray(b)) return a.length
    ? a.length===b.length&&a.every((v,i)=>shape(v,b[i]))
    : b.length<=16&&b.every(v=>shape({x:0,y:0,solid:false},v));
  return !!a&&!!b&&typeof a==="object"&&typeof b==="object"
    &&Object.keys(a).length===Object.keys(b).length
    &&Object.entries(a).every(([k,v])=>shape(v,(b as Record<string,unknown>)[k]));
}
export function valid(s: unknown):s is State {
  if (!shape(fresh(),s)) return false;
  const d=s as State;
  return d.version===1&&Object.hasOwn(names,d.scene)&&d.clock>=0
    &&["street","hard","lock","soft"].includes(d.area)&&(d.area==="street"||d.scene==="S6-001")
    &&["hook","clipped","waist"].includes(d.leash)&&["neighbor","hand","box"].includes(d.letter)
    &&[d.coat,d.umbrella].every(p=>["closet","hand","worn","rack"].includes(p))
    &&["closed","outer","inner"].includes(d.air)&&(!d.waiting||d.scene==="S6-001")
    &&!(d.leash==="clipped"&&(d.waiting||d.homeAlone||d.area==="hard"))
    &&["crate","carried","ground","net"].includes(d.hard.place)
    &&["rack","carried","ground"].includes(d.foam.place)
    &&d.water+d.bottle+d.consumed+d.spilled+d.drained===9+d.filled
    &&d.food+d.bag+d.eaten===12
    &&[d.water,d.food,d.bottle,d.consumed,d.eaten,d.drained,d.spilled,d.bag,d.filled,d.towel,d.bags,d.paws]
      .every(n=>Number.isInteger(n)&&n>=0)
    &&d.towel<=4&&d.paws<=4&&d.bottle<=9&&d.water<=4&&d.food<=4
    &&(d.mat===0||d.mat===1)&&handCount(d)<=2
    &&[d.attack,d.round,d.jump,d.result,d.evade,d.attackAge,d.catAge].every(n=>Number.isInteger(n)&&n>=0&&n<=4000)
    &&d.attack<=4&&d.result<=4&&d.jump<=36&&d.evade<=25&&(!d.round||d.scene==="W005"&&d.leash!=="clipped")
    &&(d.area!=="hard"||d.waiting||d.homeAlone)
    &&(d.hard.place==="crate"||d.area==="hard")
    &&(d.foam.place==="rack"||d.scene==="S6-001"&&d.area!=="hard")
    &&(d.foam.place!=="ground"||d.area==="soft")
    &&(!d.heldBox||d.area==="hard"&&d.hard.place!=="crate")
    &&[d.owner,d.dog,d.cat].every(p=>Number.isInteger(p.dir)&&p.dir>=0&&p.dir<8)
    &&[d.hard,d.foam,d.owner,d.dog,d.cat,...d.waste].every(p=>p.x>=-4&&p.x<=40&&p.y>=-5&&p.y<=26)
    &&[d.hard,d.foam].every(b=>b.z>=0&&b.z<30&&Math.hypot(b.vx,b.vy,b.vz)<40)
    &&navigation(d).contains(d.owner)
    &&(d.homeAlone||d.waiting||navigation(d).contains(d.dog));
}
export function load(input:unknown) {
  const base=restoreWorld(input);
  const raw=(input as {neighborhood?:unknown}|null)?.neighborhood;
  if (raw!==undefined&&!valid(raw)) throw Error("五景存档不完整，已保留原件");
  const d=raw===undefined ? fresh() : structuredClone(raw);
  if (!raw) {
    d.window=base.windowOpen?2:0;
    d.thirst=base.needs.water;
    d.fatigue=base.needs.rest;
    d.toilet=base.needs.pee;
  }
  return {base,d};
}
