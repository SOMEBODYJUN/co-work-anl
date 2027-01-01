import {describe,expect,it,vi} from "vitest";
import {fresh,hour,load,night,valid,type State} from "../src/neighborhood/state";
import {navigation,near,stand,targets} from "../src/neighborhood/map";
import {sources,type Scene} from "../src/neighborhood/catalog";
import {choices,transact} from "../src/neighborhood/actions";
import {Simulation} from "../src/neighborhood/simulation";
import {courtStep,kick} from "../src/neighborhood/court";
import {distance,point} from "../src/world/paths";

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
it("renders one set of bout clips and keeps feet continuous across the kennel rim and sofa",async()=>{
  // Trace the source crops submitted to Pixi's backing canvas. An extra street
  // dog resets the pose clock even though the combat simulation still scores.
  const noop=()=>{};
  const atlas=(await import("../src/assets/neighborhood/atlas.json")).default;
  const crops=new Map(Object.entries(atlas.frames).filter(([,f])=>f.file==="actors.png")
    .map(([id,f])=>[[f.x,f.y,f.w,f.h].join(","),id]));
  const seen=new Set<string>();
  let count=0,dogY=0,ownerY=0;
  const context={save:noop,restore:noop,translate:noop,rotate:noop,scale:noop,beginPath:noop,clip:noop,rect:noop,fillRect:noop,
    drawImage:(img:{src:string},...args:number[])=>{
      if(!img.src.includes("actors"))return;
      const frame=crops.get(args.slice(0,4).join(","));
      if(!frame)return;
      const anchorY=args[5]+atlas.frames[frame as keyof typeof atlas.frames].ay;
      if(frame.startsWith("dog."))dogY=anchorY;
      if(frame.startsWith("owner."))ownerY=anchorY;
      if(frame.startsWith("dog.")||frame.startsWith("cat.")){seen.add(frame);count++;}
    }};
  vi.stubGlobal("Image",class {async decode(){}});
  vi.stubGlobal("document",{createElement:()=>({getContext:()=>context})});
  vi.doMock("pixi.js/unsafe-eval",()=>({}));
  vi.doMock("pixi.js",()=>({
    Application:class {stage={addChild:(child:unknown)=>child};init=noop;render=noop;destroy=noop;},
    CanvasSource:class {update=noop;},Texture:class {destroy=noop;},Sprite:class {scale={set:noop};position={set:noop};},
  }));
  try{
    const {createStreetView}=await import("../src/neighborhood/render");
    const view=await createStreetView({replaceChildren:noop} as unknown as HTMLElement,new AbortController().signal);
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
      for(const frame of atlas.clips[key].frames)expect(seen.has(frame),frame).toBe(true);
    }
    const home=new Simulation();
    home.d.clock=8400;
    Object.assign(home.d.owner,{x:2.348,y:3.972});
    Object.assign(home.d.dog,{x:1.2,y:4.49,dir:0});
    const traces:number[]=[];
    for(let i=0;i<140;i++){
      if(i===73)home.call();
      if(i)tick(home,1);
      view!.draw(home);traces.push(dogY);
    }
    expect(traces[3]-traces[72]).toBeGreaterThan(14);
    expect(traces[90]).toBe(traces[72]);
    expect(traces[123]).toBe(traces[3]);
    for(let i=4;i<125;i++)expect(Math.abs(traces[i]-traces[i-1])).toBeLessThanOrEqual(2);
    home.d.clock=100;
    const id="OBJ7.W001.sofa";
    home.go(id);settle(home);view!.draw(home);
    const standing=ownerY;
    home.issue(id,choices(home.d,home.focus!).find(c=>c.verb==="sit_rest"&&!c.sub)!);
    let last=standing;
    for(let i=0;i<85;i++){
      if(i===50)home.down("KeyS");
      tick(home,1);view!.draw(home);
      if(i===49)expect(ownerY).toBeLessThan(standing-10);
      if(i===75)expect(ownerY).toBe(standing);
      if(i<78)expect(Math.abs(ownerY-last)).toBeLessThanOrEqual(2);
      last=ownerY;
    }
    view!.dispose();
  }finally{
    vi.doUnmock("pixi.js");vi.doUnmock("pixi.js/unsafe-eval");vi.unstubAllGlobals();
  }
});
