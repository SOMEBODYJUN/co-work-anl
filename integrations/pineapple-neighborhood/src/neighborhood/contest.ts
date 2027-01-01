import { distance } from "../world/paths";
import { bedtime, type State } from "./state";
import { sameDog } from "./map";

export const inviteValid=(d:State)=>d.scene==="W005"&&d.invitation>0&&sameDog(d)&&!d.sleep&&
  !bedtime(d)&&d.leash!=="clipped"&&!d.sit&&distance(d.owner,d.cat)<=3.96&&distance(d.dog,d.cat)<=1.4;
export function startRound(d:State) {
  if(!inviteValid(d))return false;
  d.round=1;d.dogHp=100;d.catHp=100;d.dogX=2.9;d.catX=5.3;
  d.attack=d.attackAge=d.jump=d.evade=d.result=d.catAge=d.invitation=d.chase=0;
  return true;
}
// Frames are active simulation steps, never elapsed system time. Wind-up, one
// impact and recovery are all serialised to avoid repeating a hit on reload.
const strikes=[
  {name:"",start:0,end:0,reach:0,hit:0},
  {name:"点扑",start:6,end:20,reach:1.24,hit:9},
  {name:"叩地爪",start:16,end:38,reach:1.45,hit:19},
  {name:"贴肩步",start:8,end:26,reach:1.04,hit:10},
  {name:"压步扑",start:20,end:47,reach:1.6,hit:26},
];
// Match the authored pose to each strike's actual impact step. The final
// frames must play before control returns, even on a short guard or dodge.
export function boutPhase(d:State,name:"dog"|"cat",totalMs:number,contactMs:number){
  if(name==="dog"&&d.evade)return (25-d.evade)/25*totalMs/1000;
  const frame=name==="cat"?d.catAge-55:d.attackAge;
  const {start,end}=name==="cat"?{start:20,end:29}:strikes[d.attack];
  if(!end||frame<0)return 0;
  const ms=frame<start?frame/start*contactMs:
    contactMs+(totalMs-contactMs)*Math.min(1,(frame-start)/(end-start));
  return ms/1000;
}
export function roundKey(d:State,key:string) {
  if(!d.round||d.result)return;
  if(key==="KeyQ"||key==="KeyE"){d.result=key==="KeyQ"?3:4;return;}
  if(d.round<60||d.attack||d.evade)return;
  if(key==="ShiftLeft"||key==="ShiftRight"){d.evade=25;return;}
  if(key==="KeyW"&&!d.jump){d.jump=36;return;}
  const strike=["","KeyJ","KeyK","KeyU","KeyI"].indexOf(key);
  if(strike>0){d.attack=strike;d.attackAge=0;}
}
export const dogHeight=(d:State)=>d.jump?Math.sin(d.jump*Math.PI/36):0;
export const roundHint=(d:State)=>d.result?"落稳后交还主人":d.round<60?"侧场 · 现在控制菠萝":
  (d.attack?strikes[d.attack].name+" · ":"")+"菠萝 "+d.dogHp+"  /  街猫 "+d.catHp+(d.catAge>=55&&d.catAge<75?" · 街猫要扑了":"");
const clamp=(x:number)=>Math.min(7.48,Math.max(.52,x));
export function roundStep(d:State,keys:Set<string>) {
  d.round++;
  if(d.jump)d.jump--;
  if(d.result){
    if(d.jump||++d.attackAge<34)return "";
    const result=d.result;
    if(result===1)d.dogWins++;
    if(result===2)d.catWins++;
    if(result<=2)d.contests++;
    d.retreatUntil=d.clock+24;
    d.result=d.round=d.attack=d.evade=0;
    d.quietUntil=d.clock+(result===4?8:1);
    return (result===1?"菠萝先得手":result===2?"街猫守住了":"一同收场")+" · 继续控制主人";
  }
  if(d.round<=60)return "";
  const facing=Math.sign(d.catX-d.dogX)||1;
  const dx=Number(keys.has("KeyD"))-Number(keys.has("KeyA"));
  const guard=keys.has("Space")&&!d.attack&&!d.evade;
  if(d.evade){d.dogX+=.073*(dx||-facing);d.evade--;}
  else if(d.attack){
    const hit=strikes[d.attack];
    d.attackAge++;
    if(d.attack>=3&&d.attackAge<hit.start)d.dogX+=facing*.042;
    if(d.attackAge===hit.start&&Math.abs(d.catX-d.dogX)<hit.reach){
      d.catHp=Math.max(0,d.catHp-hit.hit);
      d.catX+=facing*hit.hit*.021;
      if(d.catAge>46)d.catAge=0;
    }
    if(d.attackAge>=hit.end){d.attack=0;d.attackAge=0;}
  }else d.dogX+=dx*(guard||keys.has("KeyS")?.013:.049);
  if(Math.abs(d.catX-d.dogX)>1.16&&d.catAge<54)d.catX-=facing*.036;
  d.catAge=(d.catAge+1)%115;
  if(d.catAge===75&&Math.abs(d.catX-d.dogX)<1.57&&!d.evade&&dogHeight(d)<.35){
    d.dogHp=Math.max(0,d.dogHp-(guard?1:12));d.dogX-=facing*.22;
  }
  if(!d.evade&&!d.jump&&Math.abs(d.catX-d.dogX)<.78)d.catX=d.dogX+facing*.78;
  d.catX=clamp(d.catX);d.dogX=clamp(d.dogX);
  if(d.dogHp<=0||d.catHp<=0||d.round>=3660){
    d.result=d.dogHp===d.catHp?3:d.dogHp>d.catHp?1:2;
    d.attackAge=0;
  }
  return "";
}
