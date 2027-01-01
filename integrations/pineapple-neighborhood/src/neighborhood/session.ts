import barkUrl from "../assets/world/bark.wav";
import { closeWorld, discardWorld, loadWorld, onWorldCloseRequested, openWorldChat, saveWorld, worldReady } from "../app/worldBridge";
import { createStreetView } from "./render";
import { Simulation } from "./simulation";
import { blocked, choices, type Choice } from "./actions";
import { targets } from "./map";

type Panel=""|"pause"|"map"|"actions";
type Status="loading"|"ready"|"closing"|"failed";
export class StreetSession {
  sim=new Simulation();
  panel:Panel="";
  status:Status="loading";
  index=0;
  warning="";
  away=false;
  closeFailed=false;
  hover?:{id:string;x:number;y:number};
  private requested="";
  private stop=new AbortController();
  private frame=0;
  private previous=0;
  private long: number|undefined;
  private spaceAt=-1;
  private persist=Promise.resolve();
  private view?:Awaited<ReturnType<typeof createStreetView>>;
  private unlisten?:()=>void;
  private audio?:HTMLAudioElement;
  private host?:HTMLElement;
  private notify=()=>{};
  private saved=0;
  private rendered=0;
  private lastBark=0;
  private lastAssetError="";
  private zoom(step:number){
    if(!this.active)return;
    const min=this.sim.d.scene==="W001"?1:.75;
    this.sim.zoom=step===0?1:Math.min(2.25,Math.max(min,this.sim.zoom+.25*step));
    this.sim.say("视野 "+Math.round(this.sim.zoom*100)+"% · 0 复位",1);
  }
  private priorMode="";
  private get signal(){return this.stop.signal;}
  get active(){return this.status==="ready"&&!this.panel&&!this.away&&!this.signal.aborted;}
  get options(){
    const t=this.sim.focus;
    if(!t)return [];
    const list=choices(this.sim.d,t);
    // There is only one latch to open. Show the contents once visible,
    // instead of repeating the same closed-cabinet requirement on every row.
    return t.key==="closet"&&!this.sim.d.closet?list.filter(c=>c.verb==="open_close"||c.verb==="inspect"):list;
  }
  get places(){return targets(this.sim.d).sort((a,b)=>Number(!!b.exit)-Number(!!a.exit));}
  private freeze(){
    this.sim.clear();this.spaceAt=-1;
    this.hover=undefined;
    clearTimeout(this.long);this.audio?.pause();
    cancelAnimationFrame(this.frame);this.previous=0;
  }
  private resume(){
    this.freeze();
    if(this.active){
      this.host?.focus({preventScroll:true});
      this.frame=requestAnimationFrame(this.draw);
    }
    this.notify();
  }
  private focus=(away=false)=>{
    const lost=this.away;
    this.away=away||document.hidden||!document.hasFocus();
    if(this.away&&!lost){
      if(this.sim.d.round)this.panel="pause";
      this.save();
    }
    this.resume();
  };
  async start(host:HTMLElement,notify:()=>void){
    this.host=host;
    this.notify=()=>{if(!this.signal.aborted)notify();};
    try{
      const saved=await loadWorld();
      if(this.signal.aborted)return;
      this.sim=new Simulation(saved);
      this.saved=this.sim.d.clock;
      const view=await createStreetView(host,this.signal,this.sim.d);
      if(!view)return;
      if(this.signal.aborted){view.dispose();return;}
      this.view=view;view.draw(this.sim);
      this.audio=new Audio(barkUrl);
      this.sound();
      const off=await onWorldCloseRequested(()=>void this.leave());
      if(this.signal.aborted){off();return;}
      this.unlisten=off;
      await worldReady();
      if(this.signal.aborted||this.status!=="loading")return;
      const options={signal:this.signal};
      this.status="ready";
      window.addEventListener("keydown",this.down,options);
      window.addEventListener("keyup",this.up,options);
      window.addEventListener("blur",()=>this.focus(true),options);
      window.addEventListener("focus",()=>this.focus(),options);
      document.addEventListener("visibilitychange",()=>this.focus(),options);
      document.addEventListener("compositionstart",()=>this.resume(),options);
      host.addEventListener("pointermove",e=>{
        if(!this.active||this.sim.mode!=="walk")return;
        const hit=view.hit(e.clientX,e.clientY);
        const r=host.getBoundingClientRect();
        const x=Math.max(94,Math.min(r.width-94,e.clientX-r.x));
        this.hover=typeof hit==="string"?{id:hit,x,y:Math.max(50,e.clientY-r.y)}:undefined;
      },options);
      host.addEventListener("pointerleave",()=>{this.hover=undefined;},options);
      host.addEventListener("contextmenu",e=>{
        e.preventDefault();
        if(!this.active||this.sim.d.round)return;
        const hit=view.hit(e.clientX,e.clientY);
        if(typeof hit==="string")this.select(hit,true);
        else this.open("actions");
      },options);
      host.addEventListener("wheel",e=>{e.preventDefault();this.zoom(e.deltaY<0?1:-1);},{...options,passive:false});
      host.addEventListener("click",e=>{
        if(!this.active||this.sim.d.round)return;
        const hit=view.hit(e.clientX,e.clientY);
        if(typeof hit==="string")this.select(hit,false);
        else {this.requested="";this.sim.stroll(hit);}
      },options);
      this.focus();
    }catch(error){this.fail(error);}
  }
  // Bind the menu to the item under the pointer, never to a nearer bystander.
  // A second click on an explicitly selected item does the advertised action.
  private select(id:string,menu:boolean){
    const s=this.sim;
    if(s.mode==="acting")return;
    this.hover=undefined;
    this.requested="";
    if(s.mode==="walk"&&s.focus?.id===id&&(menu||s.selection===id)){
      s.selection=id;
      if(menu)this.open("actions");
      else this.tap("Space");
      return;
    }
    s.go(id);
    if(menu&&(s.destination===id||s.selection===id))this.requested=id;
    this.notify();
  }
  private fail(error:unknown){
    if(this.signal.aborted)return;
    this.freeze();this.status="failed";
    this.warning=error instanceof Error&&error.message.includes("存档")?error.message:"家门口暂时打不开，未覆盖原存档";
    if(import.meta.env.DEV)console.error(error);
    this.notify();
  }
  private draw=(now:number)=>{
    if(!this.active)return;
    try{
      const sim=this.sim,serial=sim.d.serial,barks=this.lastBark;
      sim.tick(this.previous?(now-this.previous)/1000:0,true);
      this.previous=now;
      this.view?.draw(sim);
      if(this.view?.error&&this.view.error!==this.lastAssetError){
        this.lastAssetError=this.view.error;
        sim.say("有件衣物没能载入，重新打开小世界可再试",5);
      }
      if(sim.mode!=="walk")this.hover=undefined;
      if(this.requested&&sim.mode==="walk"){
        if(sim.focus?.id===this.requested){
          this.requested="";
          this.open("actions");return;
        }
        if(this.requested!==sim.selection)this.requested="";
      }
      this.lastBark=sim.barkCount;
      if(barks!==sim.barkCount&&this.audio&&!sim.base.muted){
        this.audio.currentTime=0;void this.audio.play().catch(()=>{});
      }
      if(this.saved+7<sim.d.clock||serial!==sim.d.serial)this.save();
      if(this.rendered+85<=now||this.priorMode!==sim.mode||serial!==sim.d.serial){
        this.rendered=now;this.priorMode=sim.mode;this.notify();
      }
      this.frame=requestAnimationFrame(this.draw);
    }catch(error){this.fail(error);}
  };
  open(panel:Panel){
    if(this.status!=="ready")return;
    if(panel==="map"&&!["walk","walking"].includes(this.sim.mode))return;
    if(panel==="actions"&&(!this.options.length||this.sim.mode!=="walk")){
      this.sim.say("先点选一件物品");return;
    }
    this.panel=panel;this.index=0;this.requested="";
    if(panel)this.save();
    this.resume();
  }
  choose(id:string,c?:Choice){
    const t=this.sim.focus;
    if(c&&t&&blocked(this.sim.d,t,c))return;
    this.open("");
    if(c)this.sim.issue(id,c);
    else this.sim.go(id);
    this.notify();
  }
  tap(code:string){
    if(!this.active)return;
    this.host?.focus({preventScroll:true});
    if(code==="Escape")this.sim.cancel();
    else if(code==="Space")this.sim.primary();
    else {this.sim.down(code);this.sim.up(code);}
    if(code==="KeyE")this.audio?.pause();
    this.notify();
  }
  private down=(e:KeyboardEvent)=>{
    if(this.away||this.status!=="ready"||e.isComposing||e.ctrlKey||e.metaKey||e.altKey)return;
    const k=e.code;
    if(["Equal","Minus","Digit0","NumpadAdd","NumpadSubtract","Numpad0"].includes(k)){
      e.preventDefault();this.zoom(k.endsWith("0")?0:k==="Minus"||k==="NumpadSubtract"?-1:1);return;
    }
    if(k==="Escape"){
      e.preventDefault();
      if(e.repeat)return;
      if(this.panel)this.open("");
      else if(this.sim.canCancel)this.tap("Escape");
      else this.open("pause");
      return;
    }
    if(k==="KeyM"&&!this.sim.d.round&&!e.repeat){
      this.open(this.panel==="map"?"":"map");return;
    }
    if(this.panel==="actions"||this.panel==="map"){
      const list=this.panel==="actions"?this.options:this.places;
      if(!list.length)return;
      if(["ArrowUp","ArrowLeft","ArrowDown","ArrowRight","Enter","Space"].includes(k)){
        e.preventDefault();
        if(e.repeat)return;
        if(k==="Enter"){
          if(this.panel==="map")this.choose(this.places[this.index].id);
          else if(this.sim.focus)this.choose(this.sim.focus.id,this.options[this.index]);
        }else if(k!=="Space"){
          const offset=k==="ArrowUp"?-2:k==="ArrowDown"?2:k==="ArrowLeft"?-1:1;
          this.index=(this.index+list.length*2+offset)%list.length;
          this.notify();
          requestAnimationFrame(()=>document.querySelector("[data-cursor=true]")?.scrollIntoView({block:"nearest"}));
        }
      }
      return;
    }
    if(!this.active)return;
    if(k==="KeyX"&&!this.sim.d.round&&!e.repeat){this.open("actions");return;}
    if(k==="Tab"&&this.sim.mode==="walk"&&this.sim.nearby.length>1){
      e.preventDefault();this.sim.cycle();this.notify();return;
    }
    if(k!=="Space")this.requested="";
    if(k==="Space"||k.startsWith("Arrow"))e.preventDefault();
    if(e.repeat)return;
    if(k==="Space"&&!this.sim.d.round){
      this.spaceAt=performance.now();
      this.long=window.setTimeout(()=>{
        if(this.active&&this.spaceAt>=0){this.spaceAt=-1;this.open("actions");}
      },300);
    }else{
      if(k==="KeyE")this.audio?.pause();
      this.sim.down(k);
    }
    this.notify();
  };
  private up=(e:KeyboardEvent)=>{
    if(!this.active)return;
    if(e.code==="Space"&&this.spaceAt>=0){
      const held=performance.now()-this.spaceAt;
      this.spaceAt=-1;clearTimeout(this.long);
      if(held>=300)this.open("actions");
      else this.sim.primary();
    }else this.sim.up(e.code);
    this.notify();
  };
  private sound(){
    if(!this.audio)return;
    this.audio.volume=this.sim.base.volume;this.audio.muted=this.sim.base.muted;
  }
  volume(v?:number){
    const d=this.sim.base;
    if(v===undefined){d.muted=!d.muted;if(!d.muted&&!d.volume)d.volume=.42;}
    else {d.volume=v;d.muted=!v;}
    this.sound();this.notify();
  }
  async chat(){
    this.open("pause");
    try{await openWorldChat();}
    catch{this.warning="请在桌宠中打开对话";this.notify();}
  }
  private save(){
    if(this.status!=="ready")return;
    const state=this.sim.snapshot();
    this.saved=this.sim.d.clock;
    this.persist=this.persist.then(async()=>{
      if(this.signal.aborted)return;
      try{await saveWorld(state);if(!this.closeFailed)this.warning="";}
      catch{this.warning="保存失败，请检查可用空间";}
      this.notify();
    });
  }
  async leave(action:"close"|"discard"|"classic"="close"){
    if(this.status==="closing"||this.signal.aborted)return;
    const status=this.status;
    this.status="closing";this.freeze();this.notify();
    await this.persist;
    if(this.signal.aborted)return;
    try{
      if(action==="classic"){
        await saveWorld(this.sim.snapshot());
        window.location.replace("?window=world&classic=1");
      }else if(action==="discard"||status!=="ready")await discardWorld();
      else await closeWorld(this.sim.snapshot());
      this.dispose();
    }catch{
      this.status=status;this.closeFailed=true;this.panel="pause";
      this.warning="未能保存并离开，请重试或放弃本次更改";
      this.notify();
    }
  }
  dispose(){
    if(this.signal.aborted)return;
    this.stop.abort();this.freeze();this.unlisten?.();this.view?.dispose();
    this.audio?.removeAttribute("src");this.audio?.load();
  }
}
