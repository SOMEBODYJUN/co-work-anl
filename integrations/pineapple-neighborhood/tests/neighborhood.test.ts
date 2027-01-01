import {describe,expect,it,vi} from "vitest";
import {compass,fresh,hour,load,night,valid,type State} from "../src/neighborhood/state";
import {navigation,near,stand,targets} from "../src/neighborhood/map";
import {sources,type Scene} from "../src/neighborhood/catalog";
import {blocked,choices,shortcut,transact} from "../src/neighborhood/actions";
import {Simulation} from "../src/neighborhood/simulation";
import {courtStep,kick} from "../src/neighborhood/court";
import {boutPhase} from "../src/neighborhood/contest";
import {actionPose,propContactOffset} from "../src/neighborhood/presentation";
import {distance,pathLength,point} from "../src/world/paths";

const tick=(s:Simulation,n:number)=>{for(let i=0;i<n;i++)s.tick(1/60);};
function settle(s:Simulation){
  for(let n=0;n<2400;n++){s.tick(1/60);if(s.mode==="walk")return;}
  throw Error("route did not settle: "+s.destination+" "+s.message);
}
function doOne(s:Simulation,id:string,v:string,sub=""){
  s.go(id);settle(s);
  expect(s.focus?.id).toBe(id);
  const c=choices(s.d,s.focus!).find(a=>a.verb===v&&a.sub===sub)!;
  const seq=s.d.serial;
  s.issue(id,c);settle(s);
  expect(s.d.serial,s.message).toBe(seq+1);
  expect(valid(s.d)).toBe(true);
}
function fixture(scene:Scene,key:string,verb:string) {
  const d=fresh();d.scene=scene;
  d.leash="waist";
  if(scene==="S6-001"){
    if(["angle","iron","arch","net","crate","ball","chalk"].includes(key)){
      d.area="hard";d.waiting=true;
      Object.assign(d.dog,{x:15,y:3.2});
    }
    if(key==="door"){d.streetGate=verb==="traverse";d.waiting=true;}
    if(key==="airlock"){d.air=verb==="traverse"?"outer":"closed";d.homeAlone=true;}
    if(key==="soft"||key==="foam"){d.area="soft";d.foam.place="carried";Object.assign(d.owner,{x:19,y:8});}
    if(key==="ball"||key==="angle"||key==="arch")d.hard.place="carried";
    if(key==="net")d.hard.place="net";
    if(key==="angle")d.impacts=1;
    if(key==="iron"){d.pinned=verb==="open_close";if(verb==="hazard")d.push=3.2;}
    if(key==="chalk")d.mark=true;
    if(key==="crate"&&verb==="store_take")d.crate=true;
    if(key==="crate"&&verb==="pick_place")Object.assign(d.hard,{place:"ground",x:4,y:4});
  }
  if(key==="front"||key==="side"||key==="door_03"){
    d.front=d.side=d.slow=verb==="traverse";d.leash="clipped";
  }
  if(key==="hook"||key==="hook_item")d.leash="hook";
  if(key==="mat")d.paws=4;
  if(key==="bowl"){d.hasBottle=true;d.bottle=7;d.water=2;}
  if(key==="closet")d.closet=true;
  if(key==="shelf")d.book=verb==="read_evidence";
  if(key==="window")d.window=1;
  if(key==="store_01"){d.mail=true;d.letter="hand";}
  if(key==="linked_01")d.greeted=true;
  if(key==="contest_03"){d.familiar=true;Object.assign(d.cat,{x:19,y:7});}
  return d;
}
describe("book 8 · every source target and capability reaches a live contact",()=>{
  for(const scene of Object.keys(sources) as Scene[])for(const o of sources[scene]){
    for(const verb of o.verbs)it(o.actionIds[o.verbs.indexOf(verb)],()=>{
      const d=fixture(scene,o.id.split(".").at(-1)!,verb);
      const t=targets(d).find(t=>t.id===o.id)!;
      const f=navigation(d),at=stand(f,t)!;
      expect(at).toBeDefined();
      Object.assign(d.owner,at);
      if(!d.homeAlone&&!d.waiting)Object.assign(d.dog,at);
      expect(near(f,d,t)).toBe(true);
      const c=choices(d,t).find(c=>c.verb===verb)!;
      const before=structuredClone(d);
      const result=transact(d,t,c);
      expect(d).toEqual(before);
      expect(result.d.serial).toBe(1);
      expect(result.d.last).toBe(o.actionIds[o.verbs.indexOf(verb)]);
      if(verb==="inspect")expect(result.d.seen).toBe(o.id);
      else {
        const after={...result.d,last:"",serial:0};
        expect(after).not.toEqual(before);
      }
    });
  }
});
it("walks through all five maps and returns via the side door with one lead",()=>{
  const s=new Simulation();
  doOne(s,"OBJ7.W001.hook","store_take");
  s.call();tick(s,65);s.down("KeyF");s.up("KeyF");settle(s);
  expect(s.d.leash).toBe("clipped");
  doOne(s,"OBJ7.W001.front","open_close");doOne(s,"OBJ7.W001.front","traverse");
  doOne(s,"OBJ7.W002.movable_02","push_pull","right");
  doOne(s,"SLOT7.W002.focus","talk","greet");doOne(s,"SLOT7.W002.linked_01","pick_place");
  doOne(s,"OBJ7.W002.store_01","open_close");doOne(s,"OBJ7.W002.store_01","store_take");
  expect(s.d.letter).toBe("box");
  doOne(s,"OBJ7.W002.door_03","open_close");doOne(s,"OBJ7.W002.door_03","traverse");
  doOne(s,"G8.W004.3","traverse");doOne(s,"G8.W005.5","traverse");doOne(s,"G8.W004.4","traverse");
  doOne(s,"OBJ7.W001.side","open_close");doOne(s,"OBJ7.W001.side","traverse");
  expect(s.d.scene).toBe("W001");expect(s.d.leash).toBe("clipped");
});
it("preserves the previous world, refuses malformed saves, and commits F once at T42",()=>{
  const old=new Simulation();old.d.leash="waist";
  old.down("KeyF");tick(old,41);
  const pre=new Simulation(old.snapshot());
  expect(pre.d.leash).toBe("waist");expect(pre.action).toBeUndefined();
  tick(old,1);const post=new Simulation(old.snapshot());tick(post,300);
  expect(post.d.serial).toBe(1);expect(post.d.leash).toBe("clipped");expect(post.base.owner).toEqual(old.base.owner);
  const bad=old.snapshot();bad.neighborhood.owner.x=1e6;
  expect(()=>load(bad)).toThrow(/存档/);
});
it("an active day is four hours; sleep at home, wake nearby and co-sleep only by explicit request",()=>{
  const s=new Simulation();
  s.d.clock=14400;expect(hour(s.d)).toBe(8);
  s.d.clock=8400;expect(night(s.d)).toBe(true);tick(s,240);expect(s.d.sleep).toBe(true);
  s.go("OBJ7.W001.nest");settle(s);s.call();expect(s.d.sleep).toBe(false);
  doOne(s,"OBJ7.W001.nest","sit_rest");
  doOne(s,"OBJ7.W001.sofa","sit_rest","sleep");expect(hour(s.d)).toBeCloseTo(6,2);
});
it("checks a real rolling trajectory and the reaching strip between ball and walking hull",()=>{
  const d=fixture("S6-001","foam","practice");
  Object.assign(d.owner,{x:19.25,y:3.5});d.homeAlone=true;
  kick(d,point(1,-1),.6);
  for(let i=0;i<700;i++)courtStep(d,1/60);
  const t=targets(d).find(t=>t.key==="foam")!;
  const f=navigation(d);const q=stand(f,t)!;
  expect(distance(q,d.foam)).toBeLessThan(.83);Object.assign(d.owner,q);
  expect(near(f,d,t)).toBe(true);
});
it("forbids bypassing the lock, refreshing stock and overfilling the drying hooks",()=>{
  const d:State=fresh();d.coat="rack";d.umbrella="rack";
  const t=targets(d).find(t=>t.key==="entry")!;
  expect(()=>transact(d,t,choices(d,t)[0])).toThrow(/满/);
  d.scene="S6-001";d.area="lock";d.air="outer";
  const lock=targets(d).find(t=>t.key==="airlock")!;
  expect(()=>transact(d,lock,{verb:"open_close",sub:"inner",text:""})).toThrow();
});
function tap(s:Simulation,code:string){
  s.down(code);s.up(code);settle(s);
}
function approach(s:Simulation,id:string){
  s.go(id);settle(s);
  expect(s.focus?.id,s.message).toBe(id);
}
function primary(s:Simulation){
  const n=s.d.serial;
  s.primary();settle(s);
  expect(s.d.serial,s.message+" "+s.focus?.id).toBe(n+1);
  expect(valid(s.d)).toBe(true);
}
describe("direct controls and contextual actions",()=>{
  it("walks to the hook, takes one lead, meets the dog and goes to the hall without a menu",()=>{
    const s=new Simulation();
    tap(s,"KeyF");
    expect(s.d.leash).toBe("waist");
    expect(s.focus?.key).toBe("hook");
    primary(s);
    expect(s.d.leash).toBe("clipped");
    s.primary();settle(s);
    expect(s.focus?.key).toBe("front");
    primary(s);primary(s);
    expect(s.d.scene).toBe("W002");
    expect(s.d.serial).toBe(4);
    expect(s.focus?.key).toBe("front");
    expect(choices(s.d,s.focus!)[0].verb).toBe("open_close");
    primary(s);
    expect(s.d.scene).toBe("W002");
    expect(s.d.front).toBe(false);
  });
  it("opens the cupboard once, takes the bottle then food, and consumes each only on contact",()=>{
    const s=new Simulation();
    approach(s,"OBJ7.W001.closet");
    const first=choices(s.d,s.focus!);
    const snapshot=s.snapshot();
    expect(blocked(s.d,s.focus!,first.find(c=>c.sub==="food")!)).toMatch(/打开/);
    expect(s.snapshot()).toEqual(snapshot);
    primary(s);primary(s);primary(s);
    expect(s.d.closet&&s.d.hasBottle&&s.d.hasBag).toBe(true);
    approach(s,"OBJ7.W001.bowl");
    s.primary();tick(s,29);
    expect(s.d.water).toBe(0);expect(s.d.bottle).toBe(9);
    expect(s.cancel()).toBe(true);settle(s);
    expect(s.d.bottle).toBe(9);expect(s.d.water).toBe(0);
    primary(s);primary(s);
    expect([s.d.bottle,s.d.water,s.d.consumed]).toEqual([8,0,1]);
    doOne(s,"OBJ7.W001.bowl","care","add");
    doOne(s,"OBJ7.W001.bowl","care","eat");
    expect([s.d.bag,s.d.food,s.d.eaten]).toEqual([11,0,1]);
  });
  it("walks to the actual latch, hook or shelf with the palm on its socket at commit",()=>{
    for(const [scene,key,verb,sub,anchor] of [
      ["W001","hook","store_take","","ring"],["W001","P39","store_take","","ring"],
      ["W001","front","open_close","","hand"],["W002","front","open_close","","hand"],
      ["W001","side","open_close","","hand"],["W004","side","open_close","","hand"],
      ["W001","closet","open_close","","coat"],["W001","closet","store_take","umbrella","umbrella"],
      ["W001","entry","pick_place","towel","hand"],["W001","shelf","store_take","","book"],
      ["W001","window","open_close","","hand"],["W002","store_01","open_close","","hand"],
      ["W002","door_03","open_close","","hand"],["W004","door_03","open_close","","hand"],
    ] as const){
      const d=fresh();
      d.scene=scene;d.drip=key==="P39";d.closet=sub==="umbrella";d.towel=4;
      d.coat=key==="closet"?"closet":"worn";d.jersey=true;
      const t=targets(d).find(o=>o.key===key)!;
      Object.assign(d.owner,stand(navigation(d),t));
      if(t.exit){
        d.leash="clipped";
        Object.assign(d.dog,{x:d.owner.x+.9,y:d.owner.y});
      }
      const s=new Simulation({neighborhood:d}),label=scene+" "+key+" "+sub;
      s.issue(t.id,choices(s.d,t).find(c=>c.verb===verb&&c.sub===sub)!);
      for(let i=0;i<160&&!s.d.serial&&s.mode!=="walk";i++){
        const prev={...s.d.owner};
        tick(s,1);
        expect(s.floor.visible(prev,s.d.owner),label).toBe(true);
        expect(distance(prev,s.d.owner),label).toBeLessThan(.063);
        expect(pathLength(s.leash),label).toBeLessThanOrEqual(2.42);
      }
      expect(s.action?.committed,label+" "+s.message).toBe(true);
      expect(s.action?.pose,label).toBeTruthy();
      const offset=propContactOffset("owner",actionPose(s),compass[s.d.owner.dir],t.id,anchor,s.d)!;
      expect(distance(s.d.owner,point(t.x+offset.x,t.y+offset.y)),label).toBeLessThan(.001);
      expect(valid(s.d),label).toBe(true);
    }
  });
  it("does not walk back and forth between the cupboard and its approach point",()=>{
    const s=new Simulation();
    approach(s,"OBJ7.W001.closet");
    primary(s);
    const planted={...s.d.owner};
    for(const sub of ["water","food"]){
      s.primary();
      expect(s.action?.c.sub).toBe(sub);
      settle(s);
      expect(distance(s.d.owner,planted)).toBeLessThan(.001);
    }
    expect(s.d.hasBottle&&s.d.hasBag).toBe(true);
  });
  it("reaches the actual food and water anchors from either side of the movable bowls",()=>{
    for(const layout of ["regular","by mat","beside nest"]){
      const d=fresh();
      d.hasBag=d.hasBottle=true;
      d.bowlMoved=layout==="by mat";d.nestMoved=layout==="beside nest";
      if(layout!=="regular"){d.harness=d.dogCoat=true;d.coat="worn";}
      const s=new Simulation({neighborhood:d});
      for(const [actor,sub,pose,anchor] of [
        ["owner","one","pour","water"],["dog","drink","drink","water"],
        ["owner","add","feed","food"],["dog","eat","eat","food"]
      ] as const){
        approach(s,"OBJ7.W001.bowl");
        const t=s.focus!,serial=s.d.serial;
        s.issue(t.id,choices(s.d,t).find(c=>c.sub===sub)!);
        for(let i=0;i<900&&s.d.serial===serial&&s.mode!=="walk";i++)tick(s,1);
        expect(s.action?.committed,s.message).toBe(true);
        const dir=sub==="drink"&&!d.nestMoved?"E":"W";
        expect(s.d[actor].dir).toBe(dir==="E"?2:6);
        const offset=propContactOffset(actor,pose,dir,t.id,anchor,s.d)!;
        const at=s.feet(actor);
        expect(s.floor.contains(at)).toBe(true);
        expect(distance(at,point(t.x+offset.x,t.y+offset.y))).toBeLessThan(.016);
        expect(valid(s.d)).toBe(true);
        settle(s);
      }
      expect([s.d.consumed,s.d.eaten,s.d.bottle,s.d.bag]).toEqual([1,1,8,11]);
    }
  });
  it("takes a last millimetre step at the tray corner before going around to the food side",()=>{
    const d=fresh();
    Object.assign(d.dog,{x:2.519,y:5.403});
    Object.assign(d.owner,{x:4.3,y:5.2});
    const s=new Simulation({neighborhood:d});
    s.call();
    for(let i=0;i<60;i++){
      tick(s,1);
      expect(s.floor.contains(s.d.dog)).toBe(true);
    }
    expect(distance(s.d.owner,s.d.dog)).toBeLessThan(.7);
    expect(valid(s.snapshot().neighborhood)).toBe(true);
  });
  it("presents T42 on slow displays and retains the rest of the 250ms sample",()=>{
    const s=new Simulation();s.d.leash="waist";
    s.down("KeyF");s.up("KeyF");tick(s,41);
    s.tick(.25,true);
    expect([s.action?.frame,s.d.serial,s.d.leash]).toEqual([42,1,"clipped"]);
    s.tick(0,true);
    expect(s.action?.frame).toBe(56);
    expect(s.d.clock).toBeCloseTo(56/60);
    expect(s.d.serial).toBe(1);
  });
  it("places either shovel tip on the unmoved spot; a western reach may exceed bare hands",()=>{
    for(const [x,heading] of [[5,"E"],[.46,"W"]] as const){
      const d=fresh();d.scene="W005";d.homewear=true;
      d.waste.push({x,y:3,solid:true});
      const s=new Simulation({neighborhood:d});
      approach(s,"waste.0");
      const spot={...s.d.waste[0]};
      const tool=propContactOffset("owner","cleanup",heading,"fx.waste","opening",s.d)!;
      s.primary();
      for(let i=0;i<180&&s.mode==="meeting";i++)tick(s,1);
      tick(s,s.action!.contact-1);
      expect(s.d.waste[0]).toEqual(spot);
      expect(distance(s.feet("owner"),point(x+tool.x,3+tool.y))).toBeLessThan(.001);
      expect(s.d.owner.dir).toBe(heading==="E"?2:6);
      tick(s,1);
      expect([s.d.bags,s.d.sealed,s.d.waste.length]).toEqual([7,1,0]);
      expect(valid(s.d)).toBe(true);
    }
  });
  it("keeps the independent exit explicit and restores one stationary dog on return",()=>{
    const s=new Simulation();
    doOne(s,"OBJ7.W001.front","open_close");
    doOne(s,"OBJ7.W001.front","traverse","solo");
    expect(s.d.homeAlone).toBe(true);
    expect(s.dogHere).toBe(false);
    const next=new Simulation(s.snapshot());
    doOne(next,"OBJ7.W001.front","traverse");
    expect(next.dogHere).toBe(true);
    expect(targets(next.d).filter(t=>t.key==="P22")).toHaveLength(1);
    expect(next.d.leash).toBe("hook");
  });
  it("lets the letter move hand to hand, lost focus never grants a duplicate",()=>{
    const d=fresh();d.scene="W002";d.leash="clipped";
    const s=new Simulation({neighborhood:d});
    approach(s,"SLOT7.W002.focus");
    primary(s);
    expect(shortcut(s.d,s.focus!)?.take).toBe("SLOT7.W002.linked_01");
    primary(s);
    expect(s.d.letter).toBe("hand");
    s.primary();settle(s);
    expect(s.focus?.key).toBe("store_01");
    s.selection="";
    expect(s.focus?.key).toBe("store_01");
    primary(s);primary(s);
    expect(s.d.letter).toBe("box");
    expect(choices(s.d,s.focus!)[0].verb).toBe("open_close");
    primary(s);
    expect(targets(s.d).some(t=>t.key==="linked_01")).toBe(false);
    expect(new Simulation(s.snapshot()).d.letter).toBe("box");
  });
  it("places the dog on the waiting side, keeps it out of hard play and closes the gate behind",()=>{
    const d=fresh();Object.assign(d,{scene:"S6-001",leash:"clipped"});
    Object.assign(d.owner,{x:14.8,y:-1.2});Object.assign(d.dog,{x:14.05,y:-1.12});
    const s=new Simulation({neighborhood:d});
    approach(s,"OBJ7.S6-001.rest");
    primary(s);primary(s);
    expect(s.d.waiting).toBe(true);expect(s.d.sit).toBe("");
    const waiting={...s.d.dog};
    approach(s,"OBJ7.S6-001.door");
    primary(s);primary(s);primary(s);
    expect(s.d.area).toBe("hard");expect(s.d.streetGate).toBe(false);
    expect(s.d.dog).toEqual(waiting);
    approach(s,"OBJ7.S6-001.crate");
    primary(s);primary(s);primary(s);
    expect(s.d.hard.place).toBe("carried");expect(s.d.crate).toBe(false);
    approach(s,"OBJ7.S6-001.door");
    expect(blocked(s.d,s.focus!,choices(s.d,s.focus!)[0])).toMatch(/硬球/);
    expect(s.d.streetGate).toBe(false);
  });
  it("keeps the next airlock latch through saves on both routes and steps across the sill smoothly",()=>{
    const d=fresh();Object.assign(d,{scene:"S6-001",leash:"clipped"});
    Object.assign(d.owner,{x:17,y:-1});Object.assign(d.dog,{x:16.3,y:-1});
    let s=new Simulation({neighborhood:d});
    for(const [side,next,out] of [["outer","inner","soft"],["inner","outer","street"]] as const){
      approach(s,"OBJ7.S6-001.airlock");
      primary(s);expect(s.d.air).toBe(side);
      s.primary();
      let feet=s.feet("owner"),paws=s.feet("dog");
      for(let k=0;k<90&&s.mode!=="walk";k++){
        tick(s,1);
        expect(distance(feet,s.feet("owner"))).toBeLessThan(.12);
        expect(distance(paws,s.feet("dog"))).toBeLessThan(.12);
        feet=s.feet("owner");paws=s.feet("dog");
      }
      expect(s.d.area).toBe("lock");
      s=new Simulation(s.snapshot());
      primary(s);expect(s.d.air).toBe("closed");
      s=new Simulation(s.snapshot());
      primary(s);expect(s.d.air).toBe(next);
      primary(s);expect(s.d.area).toBe(out);
      primary(s);expect(s.d.air).toBe("closed");
    }
  });
  it("steps away from the inner sill before unclipping beside a dropped soft ball",()=>{
    const d=fresh();
    Object.assign(d,{scene:"S6-001",area:"soft",leash:"clipped",homewear:true});
    Object.assign(d.owner,{x:18.4,y:2.49});
    Object.assign(d.dog,{x:17.58,y:2.58});
    Object.assign(d.foam,{place:"ground",x:18.4,y:2.49});
    const s=new Simulation({neighborhood:d});
    s.call();tick(s,20);
    s.down("KeyF");s.up("KeyF");
    expect(s.mode).toBe("acting");
    for(let i=0;i<66;i++){
      tick(s,1);
      expect(s.floor.contains(s.d.dog)&&s.floor.contains(s.d.owner)).toBe(true);
    }
    expect(s.d.owner.y).toBeGreaterThan(d.owner.y);
    expect(s.d.leash).toBe("waist");
    expect(s.d.air).toBe("closed");
    expect(s.d.foam.place).toBe("ground");
    doOne(s,"SLOT7.S6-001.foam","practice","pickup");
  });
  it("reserves R until cancelled and moves clear of the scoop before sealing one bag",()=>{
    const d=fresh();Object.assign(d,{scene:"W005",leash:"clipped"});
    const s=new Simulation({neighborhood:d});
    s.down("KeyR");s.up("KeyR");tick(s,30);
    expect(s.mode).toBe("acting");
    s.primary();s.cancel();tick(s,90);
    expect(s.d.waste).toHaveLength(0);
    tap(s,"KeyR");
    approach(s,"waste.0");
    s.primary();tick(s,18);s.cancel();settle(s);
    expect(s.d.bags).toBe(8);expect(s.d.waste).toHaveLength(1);
    approach(s,"waste.0");
    s.primary();
    while(s.mode==="meeting")tick(s,1);
    expect(distance(s.d.dog,s.d.waste[0])).toBeGreaterThan(1);
    settle(s);expect(s.d.sealed).toBe(1);expect(s.d.bags).toBe(7);
  });
  it("cancels a wind-up without releasing the ball, then marks a real contact with borrowed chalk",()=>{
    const d=fixture("S6-001","ball","practice");
    d.chalk=true;
    const s=new Simulation({neighborhood:d});
    s.down("KeyJ");s.up("KeyJ");
    tick(s,10);
    expect(s.d.hard.place).toBe("carried");
    s.cancel();settle(s);
    expect(s.d.serial).toBe(0);
    s.down("KeyK");tick(s,42);s.clear();s.up("KeyK");tick(s,10);
    expect(s.action).toBeUndefined();
    expect(s.charge).toBe(0);
    tap(s,"KeyC");
    expect([s.d.mark,s.d.markX,s.d.markY]).toEqual([true,d.owner.x,d.owner.y]);
    s.down("KeyK");tick(s,40);s.up("KeyK");settle(s);
    expect(s.d.hard.place).toBe("ground");
    expect(s.d.hard.z).toBeGreaterThan(.36);
    expect(s.rollingAtFeet).toBeUndefined();
    expect(s.d.serial).toBe(2);
    expect(valid(s.d)).toBe(true);
  });
  it("never transfers controls on a stale G",()=>{
    const d=fresh();d.scene="W005";d.leash="waist";
    Object.assign(d.cat,{x:3.9,y:2.82});
    const s=new Simulation({neighborhood:d});
    tap(s,"KeyG");expect(s.d.round).toBe(0);
    s.d.invitation=.1;tick(s,9);
    tap(s,"KeyG");expect(s.d.round).toBe(0);
  });
  it("fits the complete approach and recovery to each live strike window",()=>{
    const d=fresh();
    for(const [attack,hit,end] of [[1,6,20],[2,16,38],[3,8,26],[4,20,47]]){
      Object.assign(d,{attack,attackAge:hit});
      expect(boutPhase(d,"dog",808,331)).toBeCloseTo(.331);
      d.attackAge=end-1;
      expect(boutPhase(d,"dog",808,331)).toBeGreaterThan(.7);
    }
    d.catAge=75;
    expect(boutPhase(d,"cat",749,342)).toBeCloseTo(.342);
  });
});
it("renders one set of bout clips and keeps feet continuous across the kennel rim and sofa",async()=>{
  // Trace the source crops submitted to the high-density canvas. An extra street
  // dog resets the pose clock even though the combat simulation still scores.
  const noop=()=>{};
  const {art:atlas}=await import("../src/neighborhood/presentation");
  const cropKey=(id:string)=>{
    const f=atlas.frames[id];return [f.file,f.x,f.y,f.w,f.h].join(",");
  };
  const crops=new Map(Object.keys(atlas.frames).filter(id=>/^(dog|owner|cat)\./.test(id)).map(id=>[cropKey(id),id]));
  const seen=new Set<string>(),stride=new Set<string>(),stack:[number,number][]=[];
  const support=new Map<string,ReturnType<typeof point>>();
  const cushion="OBJ7.W001.sofa.pressed";
  const loaded=new Set<string>(),drawn=new Set<string>();
  const file=(url:string)=>url.split("/").at(-1)!.split("?")[0];
  let count=0,dogY=0,ownerY=0,x=0,y=0;
  const context={
    save:()=>stack.push([x,y]),restore:()=>{[x,y]=stack.pop()!;},translate:(dx:number,dy:number)=>{x+=dx;y+=dy;},
    rotate:noop,scale:noop,beginPath:noop,clip:noop,rect:noop,fillRect:noop,setTransform:noop,fill:noop,ellipse:noop,
    drawImage:(img:{src:string},...args:number[])=>{
      if(!img.src||args.length!==8)return;
      drawn.add(file(img.src));
      const key=[file(img.src),...args.slice(0,4)].join(",");
      const frame=crops.get(key);
      // Compare both sockets after their actual canvas transforms. The
      // split back slice shares the original sofa's top left source pixel.
      const sofa=key===cropKey(cushion+".back");
      const socket=sofa?atlas.frames[cushion].seat:frame?.startsWith("owner.")?atlas.frames[frame].seat:undefined;
      if(socket){
        const [,,w,h,dx,dy,dw,dh]=args;
        support.set(sofa?"sofa":"owner",point(x+dx+socket[0]*dw/w,y+dy+socket[1]*dh/h));
      }
      if(!frame)return;
      if(frame.startsWith("dog."))dogY=y;
      if(frame.startsWith("owner.")){ownerY=y;stride.add(key);}
      if(frame.startsWith("dog.")||frame.startsWith("cat.")){seen.add(key);count++;}
    }};
  vi.stubGlobal("Image",class {
    onload?:()=>void;
    private url="";
    get src(){return this.url;}
    set src(value:string){this.url=value;loaded.add(file(value));queueMicrotask(()=>this.onload?.());}
    async decode(){}
  });
  vi.stubGlobal("document",{createElement:()=>({style:{},getContext:()=>context,remove:noop})});
  try{
    const {createStreetView}=await import("../src/neighborhood/render");
    const view=await createStreetView({replaceChildren:noop} as unknown as HTMLElement,new AbortController().signal);
    // scene-home is a required background, not a shirt ending in "-home".
    const arrival=new Simulation();
    view!.draw(arrival);
    expect(drawn.has("scene-home.png")).toBe(true);
    expect([...loaded].some(f=>/^char-.*-(home|P05)\.png$/.test(f))).toBe(false);
    arrival.d.homewear=true;
    view!.draw(arrival);
    await Promise.resolve();await Promise.resolve();
    drawn.clear();view!.draw(arrival);
    expect([...drawn].some(f=>/^char-.*-home\.png$/.test(f))).toBe(true);
    arrival.d.homewear=false;
    drawn.clear();view!.draw(arrival);
    expect(drawn.has("scene-home.png")).toBe(true);
    const d=fresh();
    Object.assign(d,{scene:"W005",round:69,leash:"waist",catAge:53,catX:5.2,dogX:3,dogHp:100,catHp:100});
    Object.assign(d.dog,{x:19,y:7});Object.assign(d.owner,{x:19.7,y:7});Object.assign(d.cat,{x:19.5,y:7.1});
    const s=new Simulation({neighborhood:d});
    for(const [key,n] of [["KeyK",39],["ShiftRight",28]] as const){
      s.down(key);
      for(let i=0;i<n;i++){
        tick(s,1);count=0;view!.draw(s);
        expect(count).toBe(2);
      }
      s.up(key);
    }
    for(const key of ["dog.attack.E","cat.attack.W","dog.dodge.E"] as const){
      for(const frame of atlas.clips[key].frames)expect(seen.has(cropKey(frame)),frame).toBe(true);
    }
    // Panning with the player keeps the shoes nearly stationary on screen.
    // The crop sequence must still advance with world-space distance.
    const street=new Simulation({neighborhood:{...fresh(),scene:"W002"}});
    street.down("KeyD");stride.clear();
    for(let i=0;i<60;i++){tick(street,1);view!.draw(street);}
    expect(stride.size).toBeGreaterThan(3);
    const home=new Simulation();
    home.d.clock=8400;
    Object.assign(home.d.owner,{x:2.348,y:3.972});
    Object.assign(home.d.dog,{x:1.2,y:4.49,dir:0});
    const traces:number[]=[];
    for(let i=0;i<145;i++){
      if(i===73)home.call();
      if(i)tick(home,1);
      view!.draw(home);traces.push(dogY);
    }
    expect(traces[3]-traces[72]).toBeGreaterThan(14);
    expect(traces[90]).toBe(traces[72]);
    expect(traces[130]).toBe(traces[3]);
    for(let i=4;i<131;i++)expect(Math.abs(traces[i]-traces[i-1])).toBeLessThanOrEqual(2);
    home.d.clock=100;
    const id="OBJ7.W001.sofa";
    home.go(id);settle(home);view!.draw(home);
    const standing=ownerY;
    home.issue(id,choices(home.d,home.focus!).find(c=>c.verb==="sit_rest"&&!c.sub)!);
    let last=standing;
    for(let i=0;i<110;i++){
      if(i===60)home.down("KeyS");
      tick(home,1);support.clear();view!.draw(home);
      if(i===59){
        expect(support.size).toBe(2);
        expect(distance(support.get("sofa")!,support.get("owner")!)).toBeLessThan(.001);
      }
      if(i===99)expect(ownerY).toBe(standing);
      if(i<100)expect(Math.abs(ownerY-last)).toBeLessThanOrEqual(2);
      last=ownerY;
    }
    view!.dispose();
  }finally{
    vi.unstubAllGlobals();
  }
});
