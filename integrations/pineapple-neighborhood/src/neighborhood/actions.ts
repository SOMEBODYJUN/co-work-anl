import { distance, point } from "../world/paths";
import { names, type Scene } from "./catalog";
import { court, ensure, moving, settled, swing } from "./court";
import { edges, navigation, sameDog, type Target } from "./map";
import { bedtime, day, handCount, hour, night, rain, sunrise, type State } from "./state";

export type Choice={verb:string;sub:string;text:string;power?:number};
const verbNames:Record<string,string>={inspect:"查看",open_close:"开合",traverse:"通过",store_take:"存取",
  pick_place:"取放",care:"照护",operate:"旋转灯钮",sit_rest:"坐下歇脚",tether:"扣解绳",
  observe:"观察",read_evidence:"读线索",push_pull:"推移",equip:"换装",water_use:"添水",talk:"招呼",
  contest:"请街猫来试身手",ecology:"安静靠近",practice:"试球",hazard:"卸力退避",cleanup:"清理",recall:"招呼菠萝"};
const airName=(d:State)=>d.area==="street"?"外":d.area==="soft"?"内":
  d.air==="closed"?(d.owner.y<1?"内":"外"):d.air==="outer"?"外":"内";
function open(d:State,key:string){
  switch(key){
    case "door":return d.streetGate;
    case "door_03":return d.slow;
    case "side":return d.side;
    case "front":return d.front;
    case "closet":return d.closet;
    case "store_01":return d.mail;
    case "crate":return d.crate;
    case "airlock":return d.air!=="closed";
    case "P36":return d.lid;
    default:return false;
  }
}
const tag=(d:State)=>d.leash==="hook"?"取下牵绳":d.leash==="clipped"?"解下牵绳":"扣入橙圈";
export function choices(d:State,t:Target):Choice[] {
  const items:Choice[]=[];
  const key=t.key;
  const add=(verb:string,sub="",text=verbNames[verb])=>items.push({verb,sub,text});
  const labels:Record<string,string>={
    "mat.care":"一角擦一爪","mat.pick_place":"翻到另一面","hook.store_take":d.leash==="hook"?"取下牵绳收腰":"将牵绳归钩",
    "shelf.store_take":d.book?"夹好原页归架":"取散步簿","shelf.read_evidence":"翻一页散步簿",
    "window.observe":"循山纹看楼缝","window.open_close":["推开一半","推到尽头","合上推窗"][d.window],
    "nest.push_pull":"沿墙挪窝","nest.pick_place":"转窝九十度","nest.sit_rest":d.rest==="nest"?"轻唤离窝":"请菠萝卧窝",
    "sofa.push_pull":"侧推空沙发","bowl.pick_place":d.bowlMoved?"端回窗下":"端到毯边",
    "store_01.store_take":d.letter==="box"?"取回原封便笺":"按户签投笺","linked_01.pick_place":d.letter==="hand"?"退还邻人":d.letter==="box"?"取回便笺":"接过便笺",
    "iron.open_close":d.pinned?"拔出底销":"锁回底销","iron.push_pull":"推门后退","net.store_take":"收回网兜球","net.push_pull":"拉紧或松网",
    "angle.practice":"夹角两弹","angle.read_evidence":"读墙面碰点","crate.push_pull":"沿净段推箱",
    "crate.pick_place":d.heldBox?"放下空箱":"抬起空箱","crate.store_take":d.hard.place==="crate"?"取硬球":"归还硬球",
    "foamRack.store_take":d.foam.place==="rack"?"借软球":"归还软球","soft.practice":"沿软边轻推","soft.care":"请它坐看",
    "rest.care":d.waiting?"接回菠萝":"请它在凳边等候","chalk.pick_place":d.chalk?"归还公笔":"拿起公笔",
    "P22.care":"摸摸头","P36.care":"换内垫","P36.pick_place":"收起平顶狗屋","P42.pick_place":"折回旅行包",
    "P36.sit_rest":d.rest==="P36"?"招呼出来":"请菠萝进屋","P42.sit_rest":d.rest==="P42"?"招呼出来":"请菠萝试卧",
    "P41.store_take":d.displayBook?"从陈列柜取簿":"把簿放入陈列柜",
    "P39.store_take":d.leash==="hook"?"从长架取绳":"挂绳到长架",
  };
  for(const v of t.verbs){
    const more=(sub:string,text:string)=>add(v,sub,text);
    if(v==="inspect"){add(v,"","查看"+t.title);continue;}
    if(v==="traverse"){
      add(v,"",t.exit?"前往"+names[t.exit as Scene]:key==="airlock"?
        d.area!=="lock"?"进入两门之间":d.air==="inner"?"走进缓滚区":"回到街边":
        d.area==="hard"?"回到街边":"进入硬球场");
      if(d.scene==="W001")more("solo","独自出门，留菠萝在家");
      continue;
    }
    if(v==="tether"){add(v,"",tag(d));continue;}
    if(v==="sit_rest"&&d.sit===t.id){add(v,"","起身");}
    else if(v==="open_close"&&key==="airlock") {
      const label=airName(d);
      more(label==="内"?"inner":"outer",(open(d,key)?"合上":"打开")+label+"扇");
      if(d.area==="lock"&&d.air==="closed")more(label==="内"?"outer":"inner",label==="内"?"打开外扇":"打开内扇");
    }else if(v==="store_take"&&key==="closet"){
      more("water",d.hasBottle?"放回饮水瓶":"带上饮水瓶");
      more("food",d.hasBag?"归还粮袋":"带上日常犬粮");
      more("coat",d.coat==="hand"?"挂回雨披":"取下雨披");
      more("umbrella",d.umbrella==="hand"?"挂回雨伞":"取下斜柄伞");
      more("house",d.house?"收回舷窗狗屋":"安放舷窗狗屋");
      more("travel",d.travelOpen?"收起旅行屋":"展开旅行屋");
      more("display",d.display?"收起陈列柜":"立起陈列柜");
      more("drip",d.drip?"收起长架":"安置三钩长架");
    }else if(v==="equip"){
      more("home",d.homewear?"换回外套":"换家居服");
      more("coat",d.coat==="worn"?"脱下雨披":"披上雨披");
      more("umbrella",d.umbrella==="worn"?"收合伞面":"撑起斜柄伞");
    }else if(v==="care"&&key==="bowl"){
      more("drink","请菠萝喝水");more("add","倒一份犬粮");more("eat","请菠萝进食");
    }else if(v==="water_use"){
      more("one","添一份水");more("four","添四份水");more("fill","补满饮水瓶");more("mop","吸干溢水");
    }else if(key==="entry"){
      more("towel",d.towelHung?"收巾":"晾四角巾");
      more("coat",d.coat==="rack"?"收雨披":"晾雨披");
      more("umbrella",d.umbrella==="rack"?"收伞":"挂伞沥水");
    }else if(v==="talk"){
      more("greet","听邻人托话");more("decline","今天不接笺");
      for(const [id,label] of [["jersey","P01 球衫"],["harness","P24 轻胸背"],["dogCoat","P19 犬雨披"],["travel","P42 旅行屋"]] as const)
        more(id,(d[id]?"归还":"试借")+label);
    }else if(v==="practice"&&["ball","foam"].includes(key)){
      const b=key==="foam"?d.foam:d.hard;
      more(b.place==="carried"?"put":"pickup",b.place==="carried"?"放到脚边":"捡起球");
      more("pass",key==="foam"?"低推":"轻传 J");
      if(key==="ball"){more("drive","用力射 K");more("lob","挑高");}
    }else if(v==="ecology"){
      more("approach","留出退路");more("withdraw","停步目送");more("invite","邀它到草边");
    }else if(v==="push_pull"&&key==="movable_02"){
      more("right","顺转十六度");more("left","逆转十六度");
    }else if(v==="push_pull"&&key==="focus"){
      more("left","往里推车");more("right","向外拉车");
    }else if(v==="practice"&&key==="arch"){
      more("pass","穿过小拱");more("edge","擦拱沿");more("over","挑过压顶");
    }else {
      const text=labels[key+"."+v]??(v==="open_close"?(open(d,key)?"合上":"打开")+t.title:verbNames[v]);
      add(v,"",text);
    }
    if(v==="sit_rest"&&key==="sofa")more("sleep","一起睡到第"+(day(d)+(hour(d)>=22?1:0))+"天 06:00");
    if(v==="open_close"&&key==="side"&&d.scene==="W004")more("dog","约它从低口回窝");
    if(v==="push_pull"&&key==="iron")more("pull","反向拉门后退");
    if(v==="pick_place"&&key==="mat")more("dry",d.matDry?"铺回门垫":"提角晾干");
    if(v==="pick_place"&&key==="chalk"&&d.chalk)more("mark","落一笔");
    if(v==="observe"&&key==="optics_02")more("other","从另一侧看鱼眼");
  }
  // Only change order. Every secondary variant, including turning back in
  // the lock and returning borrowed gear, remains an explicit action.
  const first=(verb:string,sub?:string)=>items.find(c=>c.verb===verb&&(sub===undefined||c.sub===sub));
  const preferred=()=>{
    const shut=first("open_close");
    if(t.verbs.includes("traverse")){
      if(shut&&!open(d,key))return shut;
      if(shut&&key!=="airlock"&&d.last===t.actionIds[t.verbs.indexOf("traverse")])return shut;
      if(key==="airlock"&&(d.area==="lock"?(d.owner.y<1)===(d.air==="outer"):
        d.last.endsWith(".airlock.traverse")))return shut;
      return first("traverse","");
    }
    switch(key){
      case "closet":
        if(!d.closet)return shut;
        if(d.coat==="hand"||d.umbrella==="hand")return first("equip",d.coat==="hand"?"coat":"umbrella");
        return !d.hasBottle?first("store_take","water"):!d.hasBag?first("store_take","food"):shut;
      case "store_01":return d.mail&&d.letter==="hand"?first("store_take"):shut;
      case "crate":return d.heldBox?first("pick_place"):
        d.crate&&["crate","carried"].includes(d.hard.place)&&!d.last.endsWith(".crate.store_take")?first("store_take"):shut;
      case "hook":return first("store_take");
      case "shelf":return first(d.book&&!d.last.endsWith(".read_evidence")?"read_evidence":"store_take");
      case "window":return d.window&&!d.view?first("observe"):shut;
      case "P36":return d.rest==="P36"?first("sit_rest"):d.lid&&!d.pad?first("care"):shut;
      case "bowl":
        if(d.spilled&&!d.towelHung&&d.towel<4)return first("water_use","mop");
        if(d.water&&d.thirst>.03&&!d.sleep)return first("care","drink");
        if(d.food&&!d.sleep)return first("care","eat");
        if(d.hasBottle&&d.thirst>.03&&!d.water)return first("water_use",d.bottle?"one":"fill");
        if(d.hasBag&&d.bag&&!d.food)return first("care","add");
        if(d.hasBottle&&d.water<4)return first("water_use",d.bottle?"one":"fill");
        return first("inspect");
      case "mat":return d.matDry?first("pick_place","dry"):d.paws?first("care"):first("pick_place","");
      case "focus":
        if(d.scene==="W005")return first("ecology",d.familiar?"invite":"approach");
        if(d.scene==="W004")return first("push_pull",d.cart<23.6?"right":"left");
        break;
      case "movable_02":return first("push_pull",d.slide>0?"left":"right");
      case "rest":return first(d.homeAlone?"sit_rest":"care");
      case "chalk":return first("pick_place","");
      case "angle":if(d.impacts&&d.hard.place!=="carried")return first("read_evidence");break;
      case "net":return first(d.netPulled?"store_take":"push_pull");
      case "iron":return d.pinned||d.push||swing(d)||d.hard.place==="carried"?shut:first("push_pull");
    }
    return shut??items.find(c=>c.verb!=="inspect");
  };
  const primary=preferred();
  const rank=(c:Choice)=>c===primary?0:c.verb==="inspect"?2:1;
  return items.sort((a,b)=>rank(a)-rank(b));
}

export type Shortcut={text:string;go?:string;key?:string;take?:string};
// Only offer a next step. It still has to walk up, use the matching target's
// own action and pass all of its conditions at contact. No inventory grants.
export function shortcut(d:State,t:Target):Shortcut|undefined {
  const go=(go:string,text:string)=>({go,text});
  const hook=()=>go(d.drip?"P39":"OBJ7.W001.hook","去取牵绳");
  const clip=()=>({key:"KeyF",text:d.leash==="clipped"?"解下牵绳":"扣好牵绳"});
  const k=t.key,complete=d.last.endsWith("."+k+".traverse");
  if(k==="bowl"&&!d.hasBag&&!d.hasBottle&&!d.food&&!d.water&&!d.spilled)return go("OBJ7.W001.closet","去取水和粮");
  if(k==="closet"&&d.hasBottle&&d.hasBag&&!d.closet)return go("OBJ7.W001.bowl","去双碗边");
  if(k==="hook"&&d.drip)return go("P39","去三钩长架");
  if(k==="hook"||k==="P39"||k==="hook_item"&&d.leash!=="clipped"){
    if(d.leash==="waist"&&!d.sleep)return clip();
    if(d.leash==="clipped")return go("OBJ7.W001.front","去门厅入口");
  }
  if(k==="P22"&&d.sleep)return {key:"KeyQ",text:"轻唤菠萝"};
  if(t.exit&&!complete&&!d.homeAlone&&!d.waiting&&d.leash!=="clipped"){
    if(d.leash==="hook"&&d.scene==="W001")return hook();
    if(d.leash==="waist")return clip();
  }
  if(d.scene==="W002"){
    if(k==="focus"&&d.greeted&&d.letter==="neighbor")return {take:"SLOT7.W002.linked_01",text:"接过便笺"};
    if(k==="linked_01"&&d.letter==="neighbor"&&!d.greeted)return go("SLOT7.W002.focus","先向邻人问好");
    if((k==="linked_01"||k==="focus")&&d.letter==="hand")return go("OBJ7.W002.store_01","去铜信箱");
  }
  if(d.scene==="W005"){
    if(k==="focus"&&d.chase===-1)return go("OBJ7.W005.contest_03","跟去草边");
    if(k==="contest_03"){
      if(!d.familiar&&d.retreatUntil<=d.clock)return go("SLOT7.W005.focus","去认识街猫");
      if(d.leash==="clipped")return clip();
    }
  }
  if(d.scene!=="S6-001")return;
  const rest=()=>go("OBJ7.S6-001.rest",d.waiting?"去接菠萝":"去等候凳");
  if(t.exit&&d.waiting)return rest();
  if(k==="door"&&!d.waiting&&!d.homeAlone&&!d.streetGate)return rest();
  if(k==="rest"&&d.leash==="clipped")return clip();
  if(k==="foamRack"&&d.foam.place==="carried"&&d.last==="P.foamRack.store_take")
    return go("OBJ7.S6-001.airlock","去缓滚双门");
  if(k==="airlock"&&d.area==="soft"&&d.air==="closed"&&d.foam.place==="carried"&&
    d.last.endsWith(".airlock.open_close"))return {take:"SLOT7.S6-001.foam",text:"放下软球"};
  if(k==="airlock"&&!d.homeAlone&&!d.waiting&&d.leash!=="clipped"&&d.foam.place!=="ground")return clip();
  if(k==="soft"&&d.leash==="clipped"&&d.foam.place==="carried")return {take:"SLOT7.S6-001.foam",text:"放下软球"};
  if(k==="foam"&&d.leash==="clipped"&&d.foam.place==="ground"&&d.foam.spin===0)return clip();
  if(k==="soft"&&d.leash==="clipped")return clip();
  if(k==="crate"&&d.streetGate)return go("OBJ7.S6-001.door","先关街侧院门");
}

export function inspect(d:State,t:Target) {
  const k=t.key;
  if(t.verbs.includes("open_close")&&!["window","iron","airlock","crate","store_01","closet"].includes(k))return open(d,k)?"门扇开足，门槛畅通":"门闩已落下";
  if(k==="focus"){
    if(d.scene==="W002")return d.letter==="neighbor"?"邻人手中有一封蜡印便笺":"一双空手";
    if(d.scene==="W004")return "停在 "+d.cart.toFixed(1)+" 米的柱间";
    return d.familiar?"街猫竖起尾巴，留意草边":"它还在观察你";
  }
  const list:Record<string,string>={
    P22:d.sleep?"菠萝睡着了":d.leash==="clipped"?"牵绳已扣好":d.rest?"菠萝正在休息":"菠萝在你身边",
    mat:(d.matDry?"提角 · ":"")+(d.mat?"细面":"粗面")+"，可见湿度 "+Math.round(d.matWet[d.mat])+"%",
    hook:d.leash==="hook"&&!d.drip?"杏皮绳还挂着":"黄铜钩尖露出来了",
    hook_item:d.leash==="clipped"?"扣在 橙圈颌后环":d.leash==="hook"?"收在挂钩":"空扣别在腰侧",
    closet:d.closet?"随身带着"+(d.hasBottle?"水瓶 ":"")+(d.hasBag?"粮袋":"")+(!d.hasBottle&&!d.hasBag?"空背包":""):"柜门合着",
    shelf:d.book||d.displayBook?"少了一本散步簿":"书签露在第 "+(d.page+1)+" 页",
    window:["玻璃合缝","半开，风正好","推到轨道尽头"][d.window],sofa:d.sit===t.id?"靠垫压低":"苔绿两人座",
    nest:d.rest==="nest"?"下颌正搭着窝沿":d.nestTurn?"缝线朝窗":"低沿朝走道",
    bowl:"左水 "+d.water+"/4 · 右粮 "+d.food+"/4 · 地上 "+d.spilled+" 份水",
    light:["熄着","半明","亮着"][d.lamp],entry:"两钩已用 "+rackCount(d)+"，巾湿 "+d.towel+" 角",
    store_01:d.mail?(d.letter==="box"?"户签对上了，原封还在":"右下格空着"):"右下格合着，铜牌可见",
    movable_02:"转片 "+d.slide+"°"+(d.slide===0?"，两道屋檐正好重合":"，街图错开"),
    linked_01:"红蜡完好，右下格的户签",movable_01:d.planter?"轮刹已落，砖道让出来了":"泥土还潮，轮在干砖线上",
    optics_02:"远片是尾，靠柱的是眼",rest_03:"内侧织垫，外侧给车留空",
    signal_01:d.prints?"趾尖向东":"风把一片黄叶盖在爪印上",rest_02:"银杏下的宽端仍有退路",
    contest_03:d.invitation?"街猫在等你按 G":"草边两道淡线，双方愿意才开场",
    iron:d.pinned?"底销落槽":swing(d)?"正在回摆":"销已拔出",
    angle:(rain(d)?"湿面":"干墙")+" · 粉迹 "+d.impacts+" 处",arch:"净宽 0.95 米 · 过拱 "+d.arch+" 次",
    net:d.hard.place==="net"?"网兜在下坠":"低兜空着",crate:d.crate?(d.hard.place==="crate"?"硬球在箱里":"箱底空着"):"箱盖合着",
    airlock:d.air==="closed"?"内外双闭":d.air==="outer"?"外开内闭":"内开外闭",soft:d.foamPress?"织边压低了":"绿色低弹包边",
    rest:d.waiting?"菠萝在凳脚等你":"向街的等候位",chalk:d.chalk?"槽里空空":"公用白粉笔",
    ball:moving(d.hard)?"拼面还在转":"硬球已停稳",foam:moving(d.foam)?"贴地轻滚":"泡棉面停下来了",
  };
  return list[k]??t.title;
}
function rackCount(d:State){return +d.towelHung+Number(d.coat==="rack")+Number(d.umbrella==="rack");}
function transfer(d:State,t:Target,solo:boolean){
  const e=edges.find(([id])=>id===t.id);
  ensure(e&&t.exit,"没有这条通路");
  ensure(!t.verbs.includes("open_close")||open(d,t.key),"先开门再通过");
  ensure(!d.waiting,"先接回凳前的菠萝");
  ensure(d.scene!=="S6-001"||settled(d)&&d.foam.place==="rack"&&d.air==="closed","关好门并归还球具再走");
  if(solo){
    ensure(d.scene==="W001"&&d.leash!=="clipped","先在家解开普通绳");
    d.homeAlone=true;
  }
  ensure(d.homeAlone||d.leash==="clipped","同行先取绳，Q 叫近后 F 扣好");
  ensure(d.homeAlone||distance(d.owner,d.dog)<1.65,"先用 Q 或 Shift 收近菠萝");
  const [,,b,x1,y1,x2,y2]=e;
  const back=d.scene===b;
  const x=back?x1:x2,y=back?y1:y2;
  const old=d.scene;
  d.scene=t.exit as Scene;
  if(back&&t.key==="side") Object.assign(d.owner,{x:1.07,y:3,dir:2});
  else if(back&&t.key==="front")Object.assign(d.owner,{x:2.663,y:1.74,dir:0});
  else Object.assign(d.owner,{x,y:y<0?y:y+(t.key==="door_03"&&back?-.62:.61),dir:0});
  if(!d.homeAlone){
    Object.assign(d.dog,{x:d.owner.x+.67,y:d.owner.y,dir:0});
    if(d.scene==="W001"&&old!=="W001")d.paws=Math.max(d.paws,2);
  }
  if(d.scene==="W001")d.homeAlone=false;
  if(t.key==="door_03"){d.slow=false;d.slowTimer=0;}
  if(t.key==="side")d.doorPass=false;
  d.invitation=0;d.chase=0;
  return "来到"+names[d.scene];
}
function leash(d:State){
  ensure(sameDog(d)&&!d.sleep&&distance(d.owner,d.dog)<1.18,"让菠萝先落稳在身边，按 Q 招呼");
  ensure(d.leash!=="hook","先到常用绳钩取绳");
  ensure(handCount(d)<=Number(d.leash==="clipped"),"先放下手中物件，合伞或归还便笺");
  ensure(!d.heldBox&&d.area!=="hard","手还忙着");
  d.leash=d.leash==="clipped"?"waist":"clipped";
  d.rest="";
  d.invitation=0;if(d.chase>0)d.chase=0;
  return d.leash==="clipped"?"牵绳扣在橙圈颌后环上":"卸力解扣，空扣已收腰";
}
function hook(d:State){
  ensure(d.leash!=="clipped","先在菠萝身旁 F 解扣");
  ensure(d.umbrella!=="worn"&&handCount(d)<2,"先合伞并空出手");
  d.leash=d.leash==="hook"?"waist":"hook";
  return d.leash==="hook"?"牵绳归钩":"牵绳在腰侧，Q 招呼，靠近按 F";
}
function moveGear(d:State,gear:"coat"|"umbrella",to:"worn"|"closet"|"rack"){
  const from=d[gear];
  ensure(from===to||from==="hand","请先到原挂位把它取到手里");
  if(from===to)ensure(handCount(d)-Number(gear==="umbrella"&&from==="worn")<2,"双手都占着");
  if(to==="worn"&&from==="hand")ensure(handCount(d)===1,"穿戴需双手，先放好绳与其他物件");
  if(to==="rack"&&from==="hand")ensure(rackCount(d)<2,"两位已满，请先收下一件");
  d[gear]=from===to?"hand":to;
  return (gear==="coat"?"雨披":"伞")+({hand:"已取在手上",worn:"已展开",closet:"已归柜",rack:"挂到沥架"})[d[gear]];
}
function vacant(d:State){
  const f=navigation(d);
  ensure(f.contains(d.owner)&&(!sameDog(d)||f.contains(d.dog)),"原位有人或爪子，移开再放");
}
function house(d:State,t:Target,v:string,sub:string){
  switch(t.key){
    case "front":case "side":case "door_03":
      if(sub==="dog"){
        ensure(!d.homeAlone&&d.leash!=="clipped"&&distance(d.owner,d.dog)<1.36,"先在低口旁解绳并请它过来");
        d.homeAlone=true;d.doorPass=true;
        Object.assign(d.dog,{x:1.2,y:4.64});
        d.rest="nest";
        return "菠萝从低口回窝，支门自行复位";
      }
      if(t.key==="front")d.front=!d.front;
      if(t.key==="side")d.side=!d.side;
      if(t.key==="door_03"){d.slow=!d.slow;d.slowTimer=d.slow?12:0;}
      return open(d,t.key)?"门扇开足，可以通过":"门闩落下";
    case "hook":case "P39":return hook(d);
    case "mat":
      if(v==="care"){
        ensure(!d.matDry,"请先铺平门垫");
        ensure(d.paws>0,"四只爪子都干了");
        ensure(!d.towelHung&&d.towel<4,"请从沥架收回干巾");
        ensure(distance(d.dog,t)<1&&sameDog(d),"请菠萝站到门垫上");
        d.towel++;d.paws--;d.matWet[d.mat]=Math.min(100,d.matWet[d.mat]+20);
        return "擦净一爪，巾上已湿 "+d.towel+" 角";
      }
      if(sub==="dry"){d.matDry=!d.matDry;return d.matDry?"提角通风":"重新铺平";}
      d.mat=1-d.mat;
      return "翻面，背面湿痕保留";
    case "closet":
      if(v==="open_close"){d.closet=!d.closet;return d.closet?"打开雨柜":"合好柜门";}
      ensure(d.closet,"先打开雨柜");
      switch(sub){
        case "home":ensure(d.coat!=="worn"&&!d.jersey,"请先脱下雨披或归还球衫");d.homewear=!d.homewear;return d.homewear?"换好家居服":"换回蓝外套";
        case "water":d.hasBottle=!d.hasBottle;return d.hasBottle?"饮水瓶入包，余 "+d.bottle+" 份":"归还饮水瓶";
        case "food":d.hasBag=!d.hasBag;return d.hasBag?"取出犬粮，余 "+d.bag+" 份":"犬粮封口入柜";
        case "coat":case "umbrella":return moveGear(d,sub,v==="equip"?"worn":"closet");
        case "house":ensure(d.rest!=="P36"&&!d.lid,"等它出来，合上侧盖");d.house=!d.house;vacant(d);return d.house?"平顶狗屋落地":"狗屋回柜";
        case "display":ensure(!d.displayBook,"先取回散步簿");d.display=!d.display;return d.display?"陈列柜靠墙放好":"陈列柜收好";
        case "travel":ensure(d.travel&&d.rest!=="P42","先向邻人借旅行屋，确认空置");d.travelOpen=!d.travelOpen;vacant(d);return d.travelOpen?"软檐支开，四脚落地":"旅行屋已卷起";
        case "drip":d.drip=!d.drip;return d.drip?"改用三钩长架":"改回基础钩";
      }
      break;
    case "shelf":
      if(v==="store_take"){
        ensure(!d.displayBook,"散步簿放在陈列柜里");
        ensure(d.book||handCount(d)<2,"手里没有空位");
        d.book=!d.book;
        return d.book?"取出散步簿":"夹好原页归架";
      }
      ensure(d.book,"先把簿子取出来");
      d.page=(d.page+1)%4;
      return ["昨日的岔路 · 沿干砖走",d.view?"窗景已经描下":"山窗留白，等一道风",d.fish?"砖鱼尾接上了":"拱廊下斜望砖鱼",d.prints?"趾印向东":"树角有叶子在翻"][d.page];
    case "P41":
      ensure(d.book||d.displayBook&&handCount(d)<2,"先取散步簿或腾一只手");
      d.book=!d.book;d.displayBook=!d.displayBook;
      return d.book?"拿起簿子":"原簿落在托脚上";
    case "window":
      if(v==="observe"){
        ensure(d.window>0,"推开一段，才能看清纱帘后面的山脊");
        d.view=night(d)?2:1;
        return d.view===2?"记下一线楼缝夜光":"把日照山纹记进散步簿";
      }
      d.window=(d.window+1)%3;return ["关窗","窗开一半","推到轨道尽头"][d.window];
    case "sofa":
      ensure(!d.sit,"座上有人，先起身");
      d.sofaMoved=!d.sofaMoved;vacant(d);return "空沙发沿墙侧移";
    case "P36":case "P42":
      ensure(d.rest!==t.key,"等菠萝出来再动");
      if(v==="care"){ensure(d.lid,"先掀起侧盖");d.pad=!d.pad;return "换了一面内垫";}
      if(v==="open_close"){d.lid=!d.lid;return d.lid?"侧盖已掀开":"勾好侧盖";}
      ensure(t.key==="P42"||!d.lid,"先合上侧盖");
      if(t.key==="P36")d.house=false;else d.travelOpen=false;
      return "收好空屋";
    case "nest":
      ensure(!d.rest&&handCount(d)===0,"须空窝，双手都能托住窝底");
      if(v==="push_pull")d.nestMoved=!d.nestMoved;else d.nestTurn=!d.nestTurn;
      vacant(d);return d.nestTurn?"窝口朝窗":"窝口朝走道";
    case "bowl":
      if(v==="pick_place"){
        ensure(handCount(d)===0,"先腾出双手");
        d.bowlMoved=!d.bowlMoved;vacant(d);return "双碗放稳，水粮余量未变";
      }
      if(v==="water_use"){
        ensure(d.hasBottle||sub==="mop","先从雨柜拿饮水瓶");
        if(sub==="fill"){ensure(d.bottle<9,"瓶已满");d.filled+=9-d.bottle;d.bottle=9;return "从小屋水管补满九份水";}
        if(sub==="mop"){ensure(d.spilled&&!d.towelHung&&d.towel<4,"地面要有溢水，手边要有干巾角");d.spilled--;d.drained++;d.towel++;return "吸干一份溢水";}
        ensure(d.bottle>0,"饮水瓶已经空了");
        const add=Math.min(sub==="four"?4:1,d.bottle);
        d.bottle-=add;d.spilled+=Math.max(0,d.water+add-4);d.water=Math.min(4,d.water+add);
        return "水碗 "+d.water+"/4 · 瓶中 "+d.bottle+" · 溢水 "+d.spilled;
      }
      if(sub==="add"){ensure(d.hasBag&&d.bag&&d.food<4,"先取粮袋，确认粮腔有空位");d.bag--;d.food++;return "粮腔添一份";}
      ensure(sameDog(d)&&distance(d.dog,t)<1&&!d.sleep,"先让菠萝走到碗边");
      if(sub==="drink"){
        ensure(d.water>0,"先往左碗添水");
        ensure(d.thirst>.03,"菠萝现在不渴");
        d.water--;d.consumed++;d.thirst=Math.max(0,d.thirst-.12);
        return "它喝掉一份，粮腔没动";
      }
      ensure(d.food>0,"粮腔还是空的");d.food--;d.eaten++;return "吃掉一份犬粮";
    case "light":d.lamp=(d.lamp+2)%3;return ["熄灯","窝灯调暗","窝灯亮了"][d.lamp];
    case "entry":
      if(sub==="coat"||sub==="umbrella")return moveGear(d,sub,"rack");
      ensure(d.towelHung||rackCount(d)<2,"两钩都满了");
      d.towelHung=!d.towelHung;
      return d.towelHung?"巾角悬在水盘上":"收好擦爪巾";
  }
  throw new RangeError("请到物件的操作侧");
}

function street(d:State,t:Target,v:string,sub:string){
  switch(t.key){
    case "store_01":
      if(v==="open_close"){d.mail=!d.mail;return d.mail?"户签对上，格口已开":"铜格合上";}
      ensure(d.mail,"先打开铜格");
      ensure(d.letter!=="neighbor","还没接到原封便笺");
      ensure(d.letter==="hand"||handCount(d)<2,"手里没有空位");
      d.letter=d.letter==="hand"?"box":"hand";
      return d.letter==="box"?"原封便笺落在右下格里":"便笺在手，原格空了";
    case "movable_02":{
      const angle=d.slide+(sub==="left"?-16:16);
      ensure(Math.abs(angle)<=48,"已到限位，可反向转动");
      d.slide=angle;
      return angle===0?"住宅门对齐商街屋檐，亮线接通":angle+"° · 两层屋檐还有偏差";
    }
    case "linked_01":
      if(d.letter==="box"){
        ensure(d.mail&&handCount(d)<2,"开格后空手接信");d.letter="hand";return "便笺已离格";
      }
      ensure(distance(d.owner,point(25.5,8.4))<1.36&&d.declineUntil<=d.clock,"请到邻人身旁交接");
      ensure(d.greeted,"先向送笺邻人打招呼");
      ensure(d.letter==="hand"||handCount(d)<2,"手中没有空位");
      d.letter=d.letter==="hand"?"neighbor":"hand";
      return d.letter==="hand"?"请投进铜信箱的右下格":"便笺回到邻人掌心";
    case "movable_01":
      d.planter=!d.planter;vacant(d);return d.planter?"带土挪动八十厘米，到柱边刹住":"花箱退回原位";
    case "optics_02":{
      const bearing=Math.atan2(t.x-d.owner.x,t.y-d.owner.y);
      const ideal=Math.atan2(sub==="other"?-.86:.86,1.27);
      ensure(Math.abs(bearing-ideal)<Math.PI/60,"请沿外圈斜向看，尾片差了一点");
      d.fish=true;return sub==="other"?"斜光从鱼眼穿过":"鱼尾接齐，记入散步簿";
    }
    case "signal_01":
      d.prints=true;return "扫开银杏叶，三枚趾印向东";
    case "contest_03":
      ensure(d.familiar&&distance(d.cat,t)<3.9,"先靠近街猫，邀它一起到草边");
      ensure(!bedtime(d)&&d.quietUntil<=d.clock,"现在不适合新追逐");
      ensure(d.leash!=="clipped"&&sameDog(d)&&!d.sleep&&distance(d.dog,t)<3.9,"请把菠萝叫到空场，靠近 F 解绳");
      ensure(!d.invitation&&!d.chase&&d.retreatUntil<=d.clock,"这次邀请还在进行");
      d.chase=8;d.contact=0;
      return "猫先走两步，菠萝追上才有邀请";
    case "focus":
      if(d.scene==="W002"){
        if(sub==="greet"){d.greeted=true;return "邻人说，请帮忙投一封笺到右下格。也可试借装备。";}
        if(sub==="decline"){d.greeted=false;d.declineUntil=d.clock+25;return "邻人先离开一会儿，原物仍随持有人";}
        ensure(["jersey","dogCoat","travel","harness"].includes(sub),"没有这件借用品");
        const k=sub as "jersey"|"dogCoat"|"travel"|"harness";
        if(k==="travel")ensure(!d.travelOpen,"先回家折起旅行屋");
        if(k==="jersey")ensure(d.coat!=="worn","先换下雨披");
        if(k==="dogCoat"||k==="harness")ensure(sameDog(d)&&distance(d.dog,d.owner)<1.45,"先让菠萝靠近试穿");
        d[k]=!d[k];
        return d[k]?"记入试借账，再次选择可归还":"原件已交还邻人";
      }
      if(d.scene==="W004"){
        const next=d.cart+(sub==="right"?1.2:-1.2);
        ensure(next>=22.4&&next<=28,"已到柱间净道尽头");
        d.cart=next;vacant(d);return "车轮滚过一段，松手停稳";
      }
      if(sub==="withdraw"){
        d.familiar=false;d.retreatUntil=d.clock+24;d.chase=d.invitation=0;
        return "街猫沿长椅下方撤走，稍后回游";
      }
      if(sub==="invite"){
        ensure(d.familiar&&!bedtime(d),"先留退路，等它愿意靠近");
        ensure(!d.chase&&!d.invitation,"已在赴约");
        d.chase=-1;
        return "街猫愿意去草边，你可以跟过去";
      }
      d.familiar=true;
      return "它竖起尾巴，愿意接受草边邀请";
  }
  throw new RangeError("这件实物不在这里");
}

function rest(d:State,t:Target,sub:string){
  if(sub==="sleep"){
    ensure(night(d),"22:00 到清晨六点间才可共眠");
    ensure(!d.homeAlone&&d.rest!==""&&d.leash!=="clipped","先解开绳，请菠萝在一个卧处躺好");
    ensure(!handCount(d)&&!d.chase&&!d.invitation&&!moving(d.hard)&&!swing(d),"先结束交接、追逐和练习");
    d.clock+=sunrise(d);d.sleep=false;d.rest="";d.sit="";d.fatigue=0;
    return "清晨六点，醒来继续散步";
  }
  if(["nest","P36","P42"].includes(t.key)){
    ensure(d.leash!=="clipped"&&!d.homeAlone,"先请菠萝回来，近身解绳");
    ensure(t.key!=="P36"||!d.lid,"先合上狗屋侧盖");
    ensure(distance(d.dog,t.at)<1.12,"先请它走近卧处");
    d.rest=d.rest===t.key?"":t.key;
    d.sleep=!!d.rest&&night(d);
    if(!d.rest)d.wakeUntil=d.clock+300;
    return d.rest?"它伏在垫上了":"菠萝站起身";
  }
  d.sit=d.sit===t.id?"":t.id;
  return d.sit?"坐一会儿，走动时起身":"让出座位";
}

// All mutations run on a draft. A rejected contact never consumes stock,
// moves a hinge, or partly updates ownership in the live state.
export function transact(state:State,t:Target,c:Choice){
  const d=structuredClone(state),{verb:v,sub}=c;
  ensure(choices(d,t).some(o=>o.verb===v&&o.sub===sub),"原动作已改变，重新选择");
  const doOne=()=>{
    if(v==="inspect") {
      const result=inspect(d,t);
      d.seen=t.id;d.seenAt=d.clock;
      return t.title+" · "+result;
    }
    if(v==="traverse"&&t.exit)return transfer(d,t,sub==="solo");
    if(t.key==="hook")ensure(!d.drip,"牵绳挂位已换到三钩长架");
    if(v==="tether")return d.leash==="hook"&&["hook","hook_item"].includes(t.key)?hook(d):leash(d);
    if(v==="sit_rest")return rest(d,t,sub);
    if(t.key==="P22"){
      ensure(!d.sleep&&distance(d.owner,d.dog)<1.1,"轻唤后让它靠近");
      d.quietUntil=d.clock+(v==="care"?4:0);
      d.rest="";d.fatigue=Math.max(0,d.fatigue-.01);
      return v==="care"?"摸摸头，它停在身边":"菠萝过来啦";
    }
    if(v==="cleanup"){
      ensure(t.index!==undefined&&d.waste[t.index]&&d.bags>0,"清理袋已用完或原处已清理");
      ensure(handCount(d)<2,"先空一只手拿短铲");
      d.waste.splice(t.index,1);d.sealed++;d.bags--;
      return "收进袋，封好袋口";
    }
    if(d.scene==="S6-001")return court(d,t,v,sub,c.power);
    if(["front","side","door_03"].includes(t.key)||d.scene==="W001")return house(d,t,v,sub);
    return street(d,t,v,sub);
  };
  const message=doOne();
  ensure(handCount(d)<=2,"先整理手里的东西");
  d.last=t.actionIds[t.verbs.indexOf(v)]??t.id+"."+v;
  d.serial++;
  return {d,message};
}

// Preview the same transaction used by the contact step, against a throwaway
// draft. Only account for approaches that the simulation actually performs.
export function blocked(d:State,t:Target,c:Choice) {
  if(c.verb==="inspect")return "";
  const dogWalk=c.verb==="care"&&(["mat","soft","rest"].includes(t.key)||t.key==="bowl"&&c.sub!=="add")
    ||c.verb==="sit_rest"&&["P36","nest","P42"].includes(t.key);
  let state=d;
  if(dogWalk&&sameDog(d)&&!d.sleep)state={...d,dog:{...d.dog,x:t.at.x,y:t.at.y}};
  if(c.verb==="traverse"&&d.leash==="clipped")state={...d,dog:{...d.dog,x:d.owner.x,y:d.owner.y}};
  if(c.verb==="observe"&&t.key==="optics_02"){
    state={...d,owner:{...d.owner,x:t.x+(c.sub==="other"?.86:-.86),y:t.y-1.27}};
  }
  try { transact(state,t,c);return ""; }
  catch(error){if(error instanceof RangeError)return error.message;throw error;}
}
