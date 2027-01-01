import { useEffect, useRef, useState } from "react";
import { names, type Scene } from "./catalog";
import { day, hour, rain } from "./state";
import { roundHint } from "./contest";
import { StreetSession } from "./session";
import "../app/world.css";
import "./neighborhood.css";

const pad=(v:number)=>String(Math.floor(v)).padStart(2,"0");
export default function StreetApp(){
  const screen=useRef<HTMLDivElement>(null);
  const [session,setSession]=useState(()=>new StreetSession());
  const [,update]=useState(0);
  useEffect(()=>{
    const current=new StreetSession();
    setSession(current);
    void current.start(screen.current!,()=>update(n=>n+1));
    return ()=>current.dispose();
  },[]);
  const s=session.sim,d=s.d,focus=s.focus,action=session.options[0];
  const ready=session.status==="ready",panel=session.panel,modal=!!panel||!ready;
  const fight=!!d.round;
  const message=session.away?"已暂停，回到窗口继续":session.warning||s.message;
  const label=s.mode==="walking"?"正在走近…":s.mode==="acting"?"稍等一下":s.mode==="meeting"?"等菠萝过来":action?.text??"招呼菠萝";
  const prompt=focus?.title||"附近";
  const buttons=(code:string,label:string,text:string)=><button onClick={()=>session.tap(code)} aria-label={label}>
      <kbd>{code.replace("Key","")}</kbd>{text}</button>;
  const title=names[d.scene];
  return <main className="world block-world" lang="zh-CN"
    data-scene={d.scene} data-area={d.area} data-ready={ready} data-paused={!session.active}
    data-mode={panel?"menu":s.mode} data-action={action?.verb??"call"} data-target={focus?.id??""}
    data-owner-x={d.owner.x} data-owner-y={d.owner.y} data-dog-x={d.dog.x} data-dog-y={d.dog.y}
    data-zoom={s.zoom} data-leash={d.leash} data-reel={s.reel} data-clock={d.clock} data-last={d.last}
    data-serial={d.serial} data-invite={s.invite} data-deposits={d.waste.length} data-window-open={!!d.window}>
    <section className="world-stage" inert={modal}>
      <div tabIndex={0} ref={screen} className="world-screen" aria-label="点击地面行走，点击物件走近，按空格互动" />
      {ready&&<>
        <div className="world-badge"><span>{fight?"草边切磋":title}</span>
          <small>{pad(hour(d))}∶{pad(hour(d)*60%60)} {rain(d)?"雨":"晴"}</small></div>
        <nav aria-label="小世界菜单">
          {!fight&&<button onClick={()=>session.open("map")} aria-label="地点">M 地点</button>}
          <button onClick={()=>void session.chat()} aria-label="打开对话">对话</button>
          <button onClick={()=>session.open("pause")} aria-label="暂停">暂停</button>
        </nav>
        {!modal&&(fight||s.invite||message)&&<div role="status" className="world-note">
          {fight?roundHint(d):s.invite?"G 应战 · Q 离开":message}</div>}
      </>}
    </section>
    <footer inert={modal}>
      {fight?<><span className="world-hint">A D 移动 W 跳 空格 守 J K 前爪 U I 肩扑</span>
        {buttons("KeyQ","和平收场","收场")}</>:<>
        <span className="world-hint"><kbd>WASD</kbd> 移动</span>
        <button className="world-action" onClick={()=>session.tap("Space")} disabled={s.mode!=="walk"}>
          <kbd>空格</kbd><strong>{label}</strong></button>
        <button onClick={()=>session.open("actions")} disabled={!focus||s.mode!=="walk"} aria-label="更多动作">动作 ▴</button>
        <span className="world-orders">
          {buttons("KeyQ","招呼菠萝","招呼")}
          {buttons("KeyF","扣解牵绳",d.leash==="clipped"?"解绳":"扣绳")}
          {buttons("KeyE","安静","安静")}
          {d.scene==="W005"&&buttons("KeyR","引导如厕","如厕")}
        </span>
      </>}
    </footer>
    {modal&&<div className="world-veil">
      <section className={"world-menu "+(panel==="map"||panel==="actions"?"place-menu":"")} role="dialog" aria-modal="true" aria-label="小世界菜单">
        <h1>{!ready?(session.status==="loading"?"菠萝正跑过来…":session.status==="closing"?"收好散步簿…":"暂时打不开小世界"):
          panel==="map"?title+" · 想去哪里？":panel==="actions"?prompt:"歇一会儿"}</h1>
        {ready&&panel==="map"&&<>
          <p>选个地方走过去，抵达后按空格。长按空格或右键查看所有动作。</p>
          <div className="place-list">{session.places.map((t,i)=>
            <button key={t.id} data-go={t.id} data-cursor={i===session.index} onClick={()=>session.choose(t.id)}>
              {t.exit?"→ "+names[t.exit as Scene]:t.title}
              {t.exit&&<small>{t.title}</small>}
            </button>)}</div>
        </>}
        {ready&&panel==="actions"&&focus&&<>
          <p>方向键选择，回车确认。一次只做一件事。</p>
          <div className="place-list">{session.options.map((c,i)=>
            <button key={c.verb+"."+c.sub} data-do={c.verb} data-variant={c.sub} data-cursor={i===session.index}
              onClick={()=>session.choose(focus.id,c)}>{c.text}</button>)}</div>
        </>}
        {ready&&panel==="pause"&&<>
          <p>第 {day(d)} 天 · {title} {pad(hour(d))}∶{pad(hour(d)*60%60)}<br/>
          {fight?"J K 前爪，U I 肩扑，Shift 绕侧。回到赛场后重新按键。":
            "M 选择去处，长按空格选动作。先从钩上取绳，Q 叫近，F 扣解，按住 Shift 收绳。滚轮调整视野。"}
          {d.scene==="S6-001"&&" 先在凳边解绳安置。硬场 J 传球，蓄 K 松开射门，空格停球，C 留粉点。缓滚区用街旁借球架。"}
          </p>
          <div className="world-audio">
            <button onClick={()=>session.volume()} aria-pressed={s.base.muted}>{s.base.muted?"开启犬声":"静音"}</button>
            <input aria-label="犬声音量" type="range" min="0" max="100" value={Math.round(s.base.volume*100)}
              onChange={e=>session.volume(Number(e.currentTarget.value)/100)}/>
            <output>{s.base.muted?0:Math.round(s.base.volume*100)}%</output>
          </div>
          {fight&&<button onClick={()=>{session.open("");session.tap("KeyQ");}}>和平收场</button>}
          <button aria-label="回访经典小世界" onClick={()=>void session.leave("classic")}>回访经典小世界</button>
          <button onClick={()=>void session.leave()}>保存并回桌面</button>
        </>}
        {ready&&<button className="world-action" aria-label="继续" onClick={()=>session.open("")}>继续 <kbd>Esc</kbd></button>}
        {session.warning&&<p role="alert">{session.warning}</p>}
        {(session.status==="failed"||session.closeFailed)&&
          <button onClick={()=>void session.leave("discard")}>不保存，返回桌面</button>}
      </section>
    </div>}
  </main>;
}
