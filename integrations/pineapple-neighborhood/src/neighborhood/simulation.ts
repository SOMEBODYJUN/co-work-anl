import { distance, pathLength, point, type Floor, type Point } from "../world/paths";
import { choices, transact, type Choice } from "./actions";
import { courtStep, inSweep, kick, moving, swing } from "./court";
import { inviteValid, roundKey, roundStep, startRound } from "./contest";
import { navigation, near, nest, sameDog, stand, targets, type Target } from "./map";
import { bedtime, facing, load, night, rain, valid, vector, type State } from "./state";

const DT=1/60;
const moves=["KeyW","KeyA","KeyS","KeyD","ArrowUp","ArrowLeft","ArrowDown","ArrowRight"];
const dirKeys=(keys:Set<string>)=>point(
  Number(keys.has("KeyD")||keys.has("ArrowRight"))-Number(keys.has("KeyA")||keys.has("ArrowLeft")),
  Number(keys.has("KeyW")||keys.has("ArrowUp"))-Number(keys.has("KeyS")||keys.has("ArrowDown")));
type Body=State["owner"];
export type Action={t:Target;c:Choice;frame:number;contact:number;end:number;committed:boolean;align?:Point;shift?:Point};
const pos=(p:Point)=>point(p.x,p.y);
function advance(a:Point,b:Point,step:number){
  const f=Math.min(1,step/Math.max(.0001,distance(a,b)));
  return point(a.x+(b.x-a.x)*f,a.y+(b.y-a.y)*f);
}
function walk(p:Body,q:Point){
  if(distance(p,q)<.0001)return false;
  p.dir=facing(q.x-p.x,q.y-p.y);p.x=q.x;p.y=q.y;
  return true;
}
function route(f:Floor,a:Point,b:Point,speed:number) {
  const path=f.route(a,b);
  if(!path.length)return pos(a);
  const next=path.slice(1).find(p=>distance(p,a)>.005)??b;
  return advance(a,next,speed*DT);
}
export class Simulation {
  d:State;
  base:ReturnType<typeof load>["base"];
  floor:Floor;
  keys=new Set<string>();
  selection="";
  route:Point[]=[];
  destination="";
  action?:Action;
  ownerMove=false;
  dogMove=false;
  catMove=false;
  dogPose="";
  dogUntil=0;
  ownerPose="";
  ownerUntil=0;
  barkCount=0;
  message="";
  messageUntil=0;
  leash:Point[]=[];
  charge=0;
  zoom=1;
  private recallUntil=0;
  private dogGoal?:Point;
  private elapsed=0;
  private scroll=0;
  private stateKey="";
  private pending?:{id:string;c:Choice};
  private dogWait=0;
  private freeGoal?:Point;
  private toilet=0;
  private nextVisit=4.8;

  constructor(saved?:unknown) {
    const {d,base}=load(saved);
    this.d=d;this.base=base;this.floor=navigation(d);
    this.refreshFloor();
    this.say("M 找地点 · 点物件走近 · 长按空格选动作",6);
  }
  get focus():Target|undefined {
    const list=targets(this.d).filter(o=>near(this.floor,this.d,o));
    return list.find(o=>o.id===this.selection)??list.sort((a,b)=>distance(a.at,this.d.owner)-distance(b.at,this.d.owner))[0];
  }
  get mode(){return this.d.round?"fight":this.action?"acting":this.route.length?"walking":this.dogWait?"meeting":"walk";}
  get reel(){return this.keys.has("ShiftLeft")||this.keys.has("ShiftRight");}
  get invite(){return !this.action&&!this.pending&&!this.route.length&&inviteValid(this.d);}
  get dogHere(){return sameDog(this.d)||this.d.waiting&&this.d.area==="street";}
  get now(){return this.scroll;}
  snapshot(){
    // Keep the classic floor, deposits and old coordinates intact.
    return structuredClone({...this.base,neighborhood:this.d});
  }
  say(text:string,seconds=3.3){this.message=text;this.messageUntil=this.scroll+seconds;}
  clear(){this.keys.clear();this.charge=0;this.elapsed=0;}
  private refreshFloor(){
    const d=this.d;
    const key=[d.scene,d.area,d.house,d.travelOpen,d.nestMoved,d.sofaMoved,d.bowlMoved,d.planter,d.cart,d.boxX,d.heldBox].join("/");
    if(key!==this.stateKey){this.floor=navigation(d);this.stateKey=key;this.leash=[];}
    if(d.leash==="clipped"&&sameDog(d))this.leash=this.floor.wrap(d.owner,d.dog,this.leash).map(pos);
    else this.leash=[];
  }
  cancel(){
    if(this.action?.committed)return false;
    this.action=undefined;this.pending=undefined;this.dogWait=0;this.dogGoal=undefined;
    this.destination="";this.route=[];this.selection="";
    this.say("收回动作");
    return true;
  }
  private get busy(){return !!(this.d.round||this.action||this.toilet);}
  private feedback(error:unknown){
    if(error instanceof RangeError){this.say(error.message,4);return;}
    throw error;
  }
  private rise(){
    if(!this.d.sit)return;
    this.d.sit="";this.ownerPose="rise";this.ownerUntil=this.scroll+.48;
  }
  private wake(){
    if(!this.d.rest&&!this.d.sleep)return;
    this.d.sleep=false;this.d.rest="";this.dogPose="wake";this.dogUntil=this.scroll+.88;
  }
  go(id:string,then?:Choice) {
    if(this.busy)return;
    const d=this.d, t=targets(d).find(t=>t.id===id);
    if(!t)return this.say("原物已不在场");
    const end=stand(this.floor,t);
    if(!end)return this.say("这一侧有东西挡住了");
    // Meet a walking dog instead of following the previous position forever.
    if(id==="P22"&&!then){this.selection=id;this.call();return;}
    if(d.sit!==id)this.rise();
    this.destination=id;this.selection="";this.pending=then?{id,c:then}:undefined;
    this.route=this.floor.route(d.owner,end).slice(1);
    if(!this.route.length){this.pending=undefined;return this.say("绕不过去，换一个入口");}
    this.say("去"+t.title,1.25);
  }
  stroll(p:Point) {
    if(this.busy)return;
    if(!this.floor.contains(p))return this.say("那里没有落脚处");
    this.cancel();this.message="";this.rise();
    this.route=this.floor.route(this.d.owner,p).slice(1);
  }
  primary(){
    if(this.busy)return;
    if(this.d.area==="hard"||this.d.area==="soft"){
      const b=this.d.area==="soft"?this.d.foam:this.d.hard;
      if(moving(b)&&distance(b,this.d.owner)<.86){
        b.vx=b.vy=b.vz=b.z=0;
        this.d.serial++;this.say("鞋底停球");return;
      }
    }
    const t=this.focus;
    if(t)this.issue(t.id,choices(this.d,t)[0]);
    else this.call();
  }
  issue(id:string,c:Choice) {
    if(this.busy)return;
    const t=targets(this.d).find(o=>o.id===id);
    if(!t||!near(this.floor,this.d,t))return this.say("先走到同一侧");
    if(c.sub==="eat"&&t.key==="bowl"){
      // The food side is on the right. Give the spotted ear and hind feet
      // room there by taking one more step before calling the dog in.
      const watch=point(t.x+1.12,t.at.y);
      if(this.floor.contains(watch)){
        this.stroll(watch);this.pending={id,c};this.destination=id;return;
      }
    }
    if(c.verb==="observe"&&t.key==="optics_02") {
      const p=point(t.x+(c.sub==="other"?.86:-.86),t.y-1.27);
      if(distance(p,this.d.owner)>.04){
        this.stroll(p);this.pending={id,c};this.destination=id;return;
      }
    }
    const anchor=stand(this.floor,t);
    if(anchor&&distance(anchor,this.d.owner)>.055&&!["P22","ball","foam"].includes(t.key)&&c.verb!=="tether"){
      this.go(id,c);return;
    }
    this.selection=t.id;this.route=[];
    this.begin(t,c);
  }
  private begin(t:Target,c:Choice){
    const d=this.d;
    this.pending=undefined;
    if(t.key==="P22"&&c.verb==="recall")return this.call();
    const isDog=c.verb==="care"&&(t.key==="mat"||t.key==="soft"||t.key==="rest"||t.key==="bowl"&&c.sub!=="add")
      ||c.verb==="sit_rest"&&["P36","nest","P42"].includes(t.key)||c.verb==="traverse"&&d.leash==="clipped";
    if(t.key==="bowl"&&(c.sub==="drink"||c.sub==="eat")&&sameDog(d)&&!d.sleep){
      const goal=point(t.x+(c.sub==="drink"?-.44:.44),t.y+.23);
      if(distance(d.dog,goal)>.015){
        if(!this.floor.contains(goal))return this.say("碗边的空隙不够，先挪开窝");
        this.wake();this.dogGoal=goal;this.pending={id:t.id,c};this.dogWait=12;
        this.say("让菠萝沿碗边走过来");return;
      }
      d.dog.dir=c.sub==="drink"?2:6;
    }
    if(isDog&&t.key!=="bowl"&&sameDog(d)&&!d.sleep&&d.leash!=="clipped"&&distance(d.dog,t.at)>1){
      this.wake();
      const goal=point(t.at.x+.44,t.at.y+.12);
      this.dogGoal=this.floor.contains(goal)?goal:pos(t.at);
      this.pending={id:t.id,c};this.dogWait=12;
      this.say("等菠萝走到身旁");return;
    }
    if(c.verb==="traverse"&&d.leash==="clipped"&&pathLength(this.leash)>1.54){
      this.pending={id:t.id,c};this.dogWait=4;this.recallUntil=this.scroll+4;return;
    }
    if(c.verb==="tether"&&d.leash!=="hook"&&pathLength(this.leash)>1.18)return this.say("先卸力并解绕，按住 Shift 收近");
    try{
      transact(d,t,c);
    }catch(error){this.feedback(error);return;}
    const clip=c.verb==="tether"&&d.leash!=="hook";
    const wipe=t.key==="mat"&&c.verb==="care";
    const pet=t.key==="P22"&&c.verb==="care";
    let align:Point|undefined,shift:Point|undefined;
    if(clip||wipe||pet){
      // The near-side ear is not mirrored. Each body uses its own hand,
      // collar-ring, crown and offered paw offsets, measured in atlas pixels.
      const home=d.scene==="W001";
      const first=wipe||d.dog.x>=d.owner.x?1:-1;
      // In a short aisle both actors can take a half-step to meet.
      approach: for(const step of [0,.15,.3,.44,.57])for(const side of [first,-first]){
        const width=wipe?(side>0?31:30):clip&&side>0?25:23;
        const rise=wipe&&side<0?2:pet?0:1;
        const feet=point(d.owner.x-side*step,d.owner.y);
        const goal=point(feet.x+side*width/(home?46:30),d.owner.y+rise/(home?34:30));
        if(this.floor.visible(d.owner,feet)&&this.floor.visible(d.dog,goal)&&this.floor.visible(feet,goal)){
          align=goal;shift=feet;d.owner.dir=side>0?2:6;d.dog.dir=side>0?6:2;break approach;
        }
      }
      if(!align)return this.say("身旁太窄，退到空处再试");
    }
    const contact=t.key==="bowl"&&c.verb!=="inspect"?30:clip?(d.leash==="clipped"?30:42):c.verb==="inspect"?8:c.verb==="traverse"?28:c.verb==="open_close"?18:23;
    const end=clip?66:contact+(c.verb==="inspect"?8:17);
    this.action={t,c,frame:0,contact,end,committed:false,align,shift};
    if(!align&&distance(d.owner,t)>.05)d.owner.dir=facing(t.x-d.owner.x,t.y-d.owner.y);
    this.message="";
  }
  private contact(a:Action){
    const t=targets(this.d).find(t=>t.id===a.t.id);
    if(!t||!near(this.floor,this.d,t)){this.say("接触中断，原物仍在原位");return;}
    try{
      const {d,message}=transact(this.d,t,a.c);
      const changed=d.scene!==this.d.scene||d.area!==this.d.area;
      if(!valid(d))throw new RangeError("落脚位被挡住了，请退半步再试");
      if(!changed&&this.d.rest&&!d.rest)this.wake();
      if(!changed&&this.d.sit&&!d.sit)this.rise();
      this.d=d;this.refreshFloor();a.committed=true;
      if(changed){this.clear();this.selection="";this.freeGoal=undefined;this.recallUntil=0;}
      this.say(message);
    }catch(error){this.feedback(error);}
  }
  call(quiet=false){
    const d=this.d;
    if(d.round){roundKey(d,quiet?"KeyE":"KeyQ");return;}
    if(d.homeAlone)return this.say(d.sleep?"菠萝在小屋睡着了":"菠萝在家等你");
    if(d.waiting)return this.say("请回隔离等候凳接它");
    if(this.busy)return;
    if(d.sleep&&distance(d.owner,d.dog)>1.7)return this.say("菠萝在睡，靠近后再轻唤");
    if(d.sleep)d.wakeUntil=d.clock+300;
    this.wake();d.chase=0;d.invitation=0;d.contact=0;
    d.quietUntil=quiet?d.clock+12:0;
    this.recallUntil=this.scroll+(quiet?0:6);
    this.dogGoal=this.freeGoal=undefined;
    this.dogWait=0;this.pending=undefined;
    if(!quiet){this.barkCount++;d.bark++;}
    this.say(quiet?"安静坐一会儿":"菠萝，过来！");
  }
  private fire(lob:boolean) {
    if(this.busy||!["hard","soft"].includes(this.d.area))return;
    try{
      const d=this.d,aim=vector(d.owner.dir);
      this.say(kick(d,aim,lob?4+Math.min(6,this.charge*6):4,lob&&this.charge>.55));
      this.ownerPose=d.area==="soft"?"crouch":"kick";this.ownerUntil=this.scroll+.5;
      d.serial++;
    }catch(error){this.feedback(error);}
    this.charge=0;
  }
  down(code:string){
    if(this.keys.has(code))return;
    this.keys.add(code);
    const d=this.d;
    if(d.round){roundKey(d,code);return;}
    if(moves.includes(code)){
      if(this.route.length||this.pending)this.cancel();
      if(!this.action){this.rise();this.selection="";}
    }
    if(code==="KeyQ"||code==="KeyE")return this.call(code==="KeyE");
    if(this.busy||this.pending)return;
    if(code==="KeyG"){
      if(this.invite&&startRound(d))this.clear();
      else this.say("须有草边近场邀请，双方愿意才能应战");
    }
    if(code==="KeyF"){
      if(!this.dogHere||d.waiting||d.leash==="hook")return this.say("先从家里取绳，带菠萝来到身边");
      const t=targets(d).find(t=>t.key==="P22");
      if(t&&distance(d.owner,d.dog)<1.18&&this.floor.visible(d.owner,d.dog))
        this.begin(t,choices(d,t).find(c=>c.verb==="tether")!);
      else this.say("先按 Q 叫到身旁，解绕后再 F");
    }
    if(code==="KeyR"){
      if(d.scene!=="W005"||d.homeAlone||d.sleep||d.waste.length>=16||d.toilet<.15)return this.say("等菠萝有需要时到银杏小径的草地");
      this.toilet=1.35;this.dogPose=d.toilet>.5?"poop":"pee";this.dogUntil=this.scroll+1.35;
    }
    if(code==="KeyC"&&d.chalk&&d.area==="hard"){
      d.mark=true;d.markX=d.owner.x;d.markY=d.owner.y;d.serial++;
      this.say("落点已标记");
    }
    if(code==="KeyJ")this.fire(false);
    if(code==="KeyK")this.charge=.001;
  }
  up(code:string){
    if(this.keys.delete(code)&&code==="KeyK"&&this.charge&&!this.d.round)this.fire(true);
  }
  private ownerStep(){
    if(this.ownerPose==="rise")return;
    const d=this.d,f=this.floor;
    const p=d.owner,dir=dirKeys(this.keys);
    const speed=(d.heldBox?1.5:3.7)*DT;
    let q=pos(p);
    if(this.route.length){
      const next=this.route[0];
      q=advance(p,next,speed);
      if(distance(q,next)<.0001&&distance(p,next)<.001){
        this.route.shift();
        if(!this.route.length){
          this.selection=this.destination;this.destination="";
          const pending=this.pending;this.pending=undefined;
          const t=targets(d).find(o=>o.id===this.selection);
          if(pending&&t)this.begin(t,pending.c);
          else if(t)this.say(t.title+" · 长按空格选动作",1.7);
          return;
        }
      }
    }else if(dir.x||dir.y){
      p.dir=facing(dir.x,dir.y);
      q=advance(p,point(p.x+dir.x,p.y+dir.y),speed);
      if(!f.visible(p,q)){
        const x=point(q.x,p.y),y=point(p.x,q.y);
        q=f.visible(p,x)&&dir.x?x:f.visible(p,y)?y:pos(p);
      }
    }
    if(d.area==="hard"&&swing(d)&&inSweep(q)&&!inSweep(p))return;
    if(d.leash==="clipped"){
      const path=f.wrap(q,d.dog,this.leash);
      if(!path.length||pathLength(path)>Math.max(this.reel?1.09:2.42,pathLength(this.leash)+.001))return;
      this.leash=path.map(pos);
    }
    this.ownerMove=walk(p,q);
  }
  private dogStep(){
    if(this.dogPose==="wake")return;
    const d=this.d;
    if(d.homeAlone){d.sleep=night(d);return;}
    if(!sameDog(d))return;
    const f=this.floor;
    if(!night(d))d.sleep=false;
    const sleepy=night(d)&&d.wakeUntil<=d.clock;
    if(sleepy&&d.scene==="W001"&&d.leash!=="clipped"&&!d.rest&&!this.pending){
      this.dogGoal=point(nest(d).x,4.67);
      if(distance(d.dog,this.dogGoal)<.08){d.rest="nest";this.dogGoal=undefined;}
    }
    if(d.rest){d.sleep=sleepy;return;}
    if(d.sleep&&distance(d.owner,d.dog)<1.1)return;
    const direct=distance(d.owner,d.dog);
    if(sleepy&&d.scene!=="W001"&&!this.ownerMove&&direct<1.15){d.sleep=true;return;}
    d.sleep=false;
    let goal=this.dogGoal;
    let speed=4.35;
    const follow=d.leash==="clipped"||this.reel||this.scroll<this.recallUntil;
    const routeToOwner=this.leash.length?[...this.leash].reverse():[];
    if(d.chase>0)goal=d.cat;
    else if(d.invitation>0)return;
    else if(!goal&&d.quietUntil>d.clock&&d.leash!=="clipped")return;
    else if(!goal&&follow) {
      const followDistance=this.reel||this.scroll<this.recallUntil?.68:1.03;
      if((routeToOwner.length?pathLength(routeToOwner):direct)<=followDistance)return;
      goal=routeToOwner.slice(1).find(p=>distance(d.dog,p)>.0001)??d.owner;
      speed=4.76;
    }else if(!goal&&d.area==="soft"&&d.foam.place==="ground"&&d.leash!=="clipped"){
      if(d.noseWait>0)return;
      if(distance(d.dog,d.foam)<.56){d.dog.dir=facing(d.foam.x-d.dog.x,d.foam.y-d.dog.y);return;}
      goal=stand(f,targets(d).find(t=>t.key==="foam")!);
      speed=1.16;
    }else if(!goal&&direct>2.7)goal=d.owner;
    else if(!goal){
      if(this.scroll>=this.nextVisit){
        this.nextVisit=this.scroll+4.8;
        const theta=d.clock*.7,p=point(d.owner.x+1.5*Math.sin(theta),d.owner.y+1.16*Math.cos(theta));
        this.freeGoal=f.contains(p)?p:undefined;
      }
      goal=this.freeGoal;speed=1.22;
    }
    if(goal) {
      if(distance(goal,d.dog)<(goal===this.freeGoal?.075:.0001)){
        if(goal===this.freeGoal){this.dogPose="sniff";this.dogUntil=this.scroll+1.1;this.freeGoal=undefined;}
      }else{
        const q=route(f,d.dog,goal,speed);
        if(d.leash!=="clipped"||pathLength(f.wrap(d.owner,q,this.leash))<=2.44)this.dogMove=walk(d.dog,q);
      }
    }
    if(this.dogWait>0){
      this.dogWait-=DT;
      const task=this.pending,t=targets(d).find(t=>t.id===task?.id);
      if(this.dogWait<=0||!task||!t){this.cancel();this.say("原路被挡住了，请换一侧");}
      else if(this.dogGoal?distance(d.dog,this.dogGoal)<.015:distance(d.dog,d.owner)<1.18) {
        this.dogGoal=undefined;this.dogWait=0;this.begin(t,task.c);
      }
    }
  }
  private catStep(){
    const d=this.d;
    if(d.scene!=="W005"||d.retreatUntil>d.clock||d.round)return;
    if(d.chase===-1){
      const goal=point(19.14,7.3);
      this.catMove=walk(d.cat,route(this.floor,d.cat,goal,2.15));
      if(distance(d.cat,goal)<.05)d.chase=0;
    }else if(d.chase>0){
      d.chase=Math.max(0,d.chase-DT);
      if(d.chase>6.4)this.catMove=walk(d.cat,route(this.floor,d.cat,point(20,7.1),1.25));
      d.contact=distance(d.cat,d.dog)<.83&&this.floor.visible(d.cat,d.dog)?d.contact+1:0;
      if(d.contact>=12&&distance(d.owner,d.cat)<3.96&&!bedtime(d)){
        d.chase=0;d.invitation=12;this.say("街猫伏低尾巴 · G 应战，Q 招呼离开",10);
      }else if(!d.chase){d.retreatUntil=d.clock+20;this.say("街猫溜走了");}
    }else if(d.invitation>0){
      d.invitation=Math.max(0,d.invitation-DT);
      if(!inviteValid(d)){d.invitation=0;d.retreatUntil=d.clock+16;this.say("这次邀请已经结束");}
    }
  }
  private weather(){
    const d=this.d;
    d.clock+=DT;this.scroll+=DT;
    d.thirst=Math.min(1,d.thirst+DT/1200);d.toilet=Math.min(1,d.toilet+DT/550);
    d.fatigue=Math.max(0,Math.min(1,d.fatigue+DT*(d.sleep?-.01:1/3600)));
    if(d.slow&&d.slowTimer>0){
      d.slowTimer=Math.max(0,d.slowTimer-DT);
      if(!d.slowTimer&&this.action?.t.key!=="door_03")d.slow=false;
    }
    if(rain(d)&&["W005","S6-001"].includes(d.scene)){
      if(d.coat==="worn")d.coatWet=100;
      if(d.umbrella==="worn")d.umbrellaWet=100;
      if(!d.homeAlone)d.paws=4;
      if(d.leash==="clipped")d.ropeWet=100;
    }
    if(d.matDry)d.matWet=d.matWet.map(n=>Math.max(0,n-DT*2));
    if(d.coat==="rack")d.coatWet=Math.max(0,d.coatWet-DT*2);
    if(d.umbrella==="rack")d.umbrellaWet=Math.max(0,d.umbrellaWet-DT*2);
    if(d.leash==="hook")d.ropeWet=Math.max(0,d.ropeWet-DT);
    if(d.towelHung&&d.towel&&Math.floor(d.clock/30)!==Math.floor((d.clock-DT)/30))d.towel--;
    if(this.messageUntil<=this.scroll)this.message="";
    if(this.charge)this.charge+=DT;
  }
  private step(){
    this.weather();
    const d=this.d;
    this.ownerMove=this.dogMove=this.catMove=false;
    if(this.scroll>=this.dogUntil)this.dogPose="";
    if(this.scroll>=this.ownerUntil)this.ownerPose="";
    if(d.round){
      const {dogX,catX}=d;
      const result=roundStep(d,this.keys);
      this.dogMove=d.dogX!==dogX;
      this.catMove=d.catX!==catX;
      if(result||d.round===60)this.clear();
      if(result)this.say(result);
      return;
    }
    this.catStep();
    courtStep(d,DT);
    if(this.toilet){
      this.toilet=Math.max(0,this.toilet-DT);
      if(!this.toilet){
        d.waste.push({...pos(d.dog),solid:d.toilet>.5});d.toilet=0;d.serial++;
        this.say("走近按空格，用短铲清理");
      }
    }else if(this.action){
      const a=this.action;
      if(a.align&&a.frame<14){
        // Close the last step during the crouch; the feet stay planted
        // through the contact and when returning to the idle pose.
        if(a.shift)d.owner.x+=(a.shift.x-d.owner.x)/(14-a.frame);
        d.dog.x+=(a.align.x-d.dog.x)/(14-a.frame);
        d.dog.y+=(a.align.y-d.dog.y)/(14-a.frame);
      }
      if(++a.frame===a.contact)this.contact(a);
      if(a.frame>=a.end)this.action=undefined;
    }else{
      if(!this.dogWait)this.ownerStep();
      if(!this.action)this.dogStep();
    }
    this.refreshFloor();
  }
  tick(seconds:number) {
    this.elapsed+=Math.min(.25,Math.max(0,seconds));
    while(this.elapsed>=DT-1e-9){this.elapsed-=DT;this.step();}
  }
}
