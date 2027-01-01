import { useEffect, useRef, useState } from "react";
import { blocked, inspect, shortcut } from "./actions";
import { names, type Scene } from "./catalog";
import { day, facing, hour, rain } from "./state";
import { landmark } from "./map";
import { roundHint } from "./contest";
import { StreetSession } from "./session";
import "../app/world.css";
import "./neighborhood.css";

const pad=(v:number)=>String(Math.floor(v)).padStart(2,"0");
const area={street:"街边",lock:"双门之间",soft:"缓滚区",hard:"硬球场"};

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

  const s=session.sim,d=s.d,focus=s.focus;
  const ready=session.status==="ready",panel=session.panel,modal=!!panel||!ready;
  const fight=!!d.round,busy=s.mode!=="walk";
  const choices=session.options,action=choices[0];
  const step=focus?shortcut(d,focus):undefined;
  const trap=!!s.rollingAtFeet;
  const reason=!trap&&!step&&focus&&action&&!busy?blocked(d,focus,action):"";
  const places=session.places,visit=places.find(t=>t.id===s.destination);
  const guide=!busy&&!modal&&!s.invite?landmark(d,places):undefined;
  const arrow=guide&&["↑","↗","→","↘","↓","↙","←","↖"][facing(guide.at.x-d.owner.x,guide.at.y-d.owner.y)];
  const hover=session.hover,pointed=hover&&places.find(t=>t.id===hover.id);
  const title=names[d.scene];
  const location=title+(d.scene==="S6-001"?" · "+area[d.area]:"");
  const message=session.away?"已暂停，回到窗口继续":session.warning||s.message;
  const label=s.mode==="walking"?"走近中":s.mode==="acting"?s.action?.c.text??"等菠萝方便":s.mode==="meeting"?"等菠萝过来":
    trap?"鞋底停球":step?.text??action?.text??"招呼菠萝";
  const prompt=visit?.title||s.action?.t.title||focus?.title||"自由散步";
  const hint=reason||(busy?s.canCancel?"接触前可以取消":"正在收手":
    focus?inspect(d,focus):d.area==="hard"?"J 轻传 · 按住 K 射门":d.leash==="clipped"?"按住 Shift 收近菠萝":"点地面走动，右键选动作");
  const buttons=(code:string,label:string,text:string)=><button onClick={()=>session.tap(code)} aria-label={label}>
      <kbd>{code.replace("Key","")}</kbd>{text}</button>;
  return <main className="world block-world" lang="zh-CN"
    data-scene={d.scene} data-area={d.area} data-ready={ready} data-paused={!session.active}
    data-mode={panel?"menu":s.mode} data-action={trap?"stop":step?.go?"go":step?.key??(step?.take?"pick_place":action?.verb??"call")}
    data-target={focus?.id??""} data-variant={action?.sub??""} data-contact={s.action?.committed??false}
    data-reach={s.action?.blend??0} data-asleep={d.sleep} data-rest={d.rest} data-seated={!!d.sit}
    data-owner-x={d.owner.x} data-owner-y={d.owner.y} data-dog-x={d.dog.x} data-dog-y={d.dog.y}
    data-zoom={s.zoom} data-leash={d.leash} data-reel={s.reel} data-clock={d.clock} data-last={d.last}
    data-serial={d.serial} data-invite={s.invite} data-deposits={d.waste.length} data-window-open={!!d.window}>
    <section className="world-stage" inert={modal}>
      <div tabIndex={0} ref={screen} className="world-screen" aria-label="点物件走近，再点或空格互动，右键查看更多动作" />
      {ready&&<>
        <div className="world-badge"><span>{fight?"草边切磋":location}</span>
          <small>{pad(hour(d))}∶{pad(hour(d)*60%60)} {rain(d)?"雨":"晴"}</small></div>
        <nav aria-label="小世界菜单">
          {!fight&&<button onClick={()=>session.open("map")} disabled={busy&&s.mode!=="walking"} aria-label="地点"><kbd>M</kbd>地点</button>}
          <button onClick={()=>void session.chat()} aria-label="打开对话">对话</button>
          <button onClick={()=>session.open("pause")} aria-label="暂停">暂停</button>
        </nav>
        {guide&&guide.id!==focus?.id&&!message&&<button className="waypoint" onClick={()=>session.choose(guide.id)}
          title="沿路走过去" data-guide={guide.id}>
          <b aria-hidden="true">{arrow}</b>{guide.exit?names[guide.exit as Scene]:guide.title}
        </button>}
        {!modal&&pointed&&hover&&<span className="item-tip"
          style={{left:hover.x,top:hover.y}}>
          {pointed.exit?"去"+names[pointed.exit as Scene]:pointed.title}
          {s.selection===pointed.id&&focus?.id===pointed.id?" · "+label:""}
        </span>}
        {!modal&&(fight||s.invite||message)&&<div role="status" className="world-note">
          {fight?roundHint(d):s.invite?"街猫等你回应 · G 应战 · Q 离开":message}</div>}
      </>}
    </section>
    <footer inert={modal}>
      {fight?<><span className="world-hint">A D 移动 W 跳 空格 守 J K 前爪 U I 肩扑</span>
        {buttons("KeyQ","和平收场","收场")}</>:<>
        <div className="focus-info">
          <strong>{prompt}</strong>
          {!busy&&s.nearby.length>1&&<button aria-label="切换附近物件" title="Tab 切换附近物件"
            onClick={()=>{s.cycle();screen.current?.focus();}}>Tab ↔</button>}
          <small title={hint} data-blocked={!!reason}>{hint}</small>
        </div>
        <button className="world-action" onClick={()=>session.tap("Space")} disabled={busy||!!reason} title={reason||label}>
          <kbd>空格</kbd><strong>{label}</strong></button>
        {s.canCancel?<button onClick={()=>session.tap("Escape")}><kbd>Esc</kbd>取消</button>:
          <button onClick={()=>session.open("actions")} disabled={!focus||busy} aria-label="更多动作"><kbd>X</kbd>更多</button>}
        <span className="world-orders">
          {buttons("KeyQ","招呼菠萝","招呼")}
          {buttons("KeyF","扣解牵绳",d.leash==="hook"?"取绳":d.leash==="clipped"?"解绳":"扣绳")}
          {buttons("KeyE","安静","安静")}
          {d.scene==="W005"&&buttons("KeyR","引导如厕","如厕")}
        </span>
      </>}
    </footer>
    {modal&&<div className="world-veil">
      <section className={"world-menu "+(panel==="map"||panel==="actions"?"place-menu":"")} role="dialog" aria-modal="true" aria-label="小世界菜单">
        <h1>{!ready?(session.status==="loading"?"菠萝正跑过来…":session.status==="closing"?"收好散步簿…":"暂时打不开小世界"):
          panel==="map"?location:panel==="actions"?prompt:"歇一会儿"}</h1>
        {ready&&panel==="map"&&<>
          <p>点选目的地，主人会走到它旁边。</p>
          <div className="place-list">{places.map((t,i)=>
            <button key={t.id} data-go={t.id} data-exit={!!t.exit} data-cursor={i===session.index} onClick={()=>session.choose(t.id)}>
              {t.exit?"→ "+names[t.exit as Scene]:t.title}
              {t.exit&&<small>{t.title}</small>}
              {t.held&&<small>随身</small>}
            </button>)}</div>
        </>}
        {ready&&panel==="actions"&&focus&&<>
          <p>{inspect(d,focus)}</p>
          <div className="place-list">{choices.map((c,i)=>{
            const why=blocked(d,focus,c);
            return <button key={c.verb+"."+c.sub} data-do={c.verb} data-variant={c.sub} data-cursor={i===session.index}
              disabled={!!why} onClick={()=>session.choose(focus.id,c)}>{c.text}{why&&<small>{why}</small>}</button>;
          })}</div>
        </>}
        {ready&&panel==="pause"&&<>
          <p>第 {day(d)} 天 · {location} {pad(hour(d))}∶{pad(hour(d)*60%60)}</p>
          <p>{fight?"J K 前爪，U I 肩扑，Shift 绕侧。回到赛场后重新按键。":
            "点地面或 WASD 走动，滚轮缩放。点一下走近，再点或按空格互动。右键或 X 选动作，M 找地点。"}
          {!fight&&(d.scene==="S6-001"?" 先在凳边解绳安置。硬场 J 传球，蓄 K 松开射门，空格停球，C 留粉点。缓滚区用街旁借球架。":
            " F 取绳、扣解，按住 Shift 收绳，Q 叫菠萝。")}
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
