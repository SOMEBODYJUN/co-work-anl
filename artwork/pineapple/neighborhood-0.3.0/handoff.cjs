// Keep the approved 8.0 IDs and the texture slices in a single joinable record.
// This is the authoring catalogue. The engine needs only assets/atlas.json.
const fs=require('node:fs'),path=require('node:path')
const {manifest,idOf:I}=require('./textures.cjs')
const atlas=require('../../../integrations/pineapple-neighborhood/assets/atlas.json')
const {frames:F,clips:C}=atlas
const points={
  inspect:['owner.idle.S'], open_close:['owner.reach'], traverse:['owner.walk.N','dog.walk.N'],
  care:['owner.crouch'],pick_place:['owner.lower'],tether:['owner.clip','owner.release','dog.chin'],
  store_take:['owner.reach'],equip:['owner.reach'],read_evidence:['owner.read'],observe:['owner.idle.N'],
  sit_rest:['owner.sit','owner.rise'],push_pull:['owner.push'],water_use:['owner.pour'],operate:['owner.reach'],
  talk:['neighbor.give.W','owner.letter'],contest:['dog.attack','dog.dodge','cat.attack','cat.dodge'],
  ecology:['cat.walk.E','cat.walk.W','owner.crouch'],hazard:['owner.run.W'],practice:['owner.kick']
}
const specific={
  '2.care':['owner.wipe','dog.paw'],'3.store_take':['owner.reach'],'8.sit_rest':['dog.lie','dog.sleep','dog.wake'],
  '9.care':['owner.feed','dog.drink'],'14.store_take':['owner.letter'],'18.pick_place':['owner.letter'],
  '20.push_pull':['owner.push.E','owner.push.W'],'23.push_pull':['owner.push.W','owner.push.E'],
  '38.care':['dog.sit'],'39.care':['dog.sit'],'38.practice':['owner.crouch','dog.sniff'],
  '43.practice':['owner.crouch','dog.sniff'],'42.practice':['owner.kick.E','owner.kick.W']
}
const equipment=[
  ['owner.S.0','owner.S.0.jacket'],['owner.S.0.home'],['P01','owner.S.0.P01'],
  ['P05','owner.S.0.P05'],['P10','P10.open'],['P22','P22.ring','dog.E.0'],
  ['P24','dog.E.0.P24'],['P19','dog.E.0.P19'],['P26',I(12),'P26.loop','P26.clip','P26.open'],
  ['P14','P14.scoop','P14.bag'],['P29','P29.open','fx.food'],['P35','P35.pour','fx.drop'],
  [I(9),I(9,'empty'),'P33'],[I(2),I(2,'flip'),I(2,'wet'),I(2,'flipWet')],
  ['P40','P40.fold','P40.0','P40.1','P40.2','P40.3','P40.4'],
  ['P36','P36.open','P36.empty','P36.pad'],[I(8),I(8,'pressed'),I(8,'turn'),'P37.rim'],
  ['P39.empty','P39.umbrella','P39'],['P41','P41.empty','P41.open'],['P42','P42.awning','P42.closed','P42.fold']
]
const tiles=[
  ['tile.wood','tile.birch'],['tile.wall','prop.wall'],['tile.trim','prop.threshold'],[I(6),I(6,'half'),I(6,'open'),I(11)],
  ['tile.brick','prop.plate'],['prop.column','prop.arch'],['tile.stone','tile.masonry',I(21),I(21,'join')],
  ['tile.eave','prop.eave','prop.drain',I(19),I(24)],['tile.dirt','tile.edge','tile.wet'],
  ['tile.grass','prop.tuft','prop.grass'],['prop.tree','prop.root',I(29),I(29,'flip')],['prop.bush',I(30)],
  ['tile.court','prop.circle','fx.chalk'],['tile.red','prop.masonry',I(33),I(34)],
  ['prop.fence','tile.mesh','prop.pin',I(31),I(32)],['tile.felt','prop.bumper',I(37),I(38)]
]
const contacts=[
  ['owner.reach.E','owner.pose.14','hand','P26.loop'],
  ['owner.clip.W','owner.contact.6','clip','dog.care.2','ring'],
  ['owner.pet.E','owner.contact.1','hand','dog.W.0','head'],
  ['owner.wipe.W','owner.pose.10','hand','dog.care.4','paw'],
  ['owner.pour.E','owner.pose.5','hand',I(9),'water'],
  ['owner.sit.S','owner.contact.16','seat',I(7,'pressed'),'seat'],
  ['dog.sleep.E','dog.pose.6','body',I(8,'pressed'),'seat'],
  ['owner.pad.W','owner.contact.8','hand','P36.open','opening'],
  ['owner.cleanup.E','owner.pose.6','hand','P14.scoop']
]
const index={
  reference:manifest.artDirectionApproval.referenceCommit, sourceVersion:manifest.sourceVersion,
  purpose:'交接用资源索引。动作列出可用姿势，实际触发、时刻和世界坐标由运行时决定。',
  objects:manifest.items.map(({id,scene,label,board,cell,actionIds,capabilities,sourceRefs,assetTaskRef},i)=>({
    id,scene,label,board,cell,sourceRefs,assetTaskRef,
    states:[id,...Object.keys(F).filter(k=>k.startsWith(id+'.')&&!/\.(front|back|hand|paw)$/.test(k))],
    layers:[id+'.back',id+'.front'],
    actions:actionIds.map((source,j)=>{
      const verb=capabilities[j],clips=specific[i+'.'+verb]||points[verb]
      return {source,verb,clips,release:['owner.crouch','owner.lower','owner.clip','owner.wipe','owner.pour'].includes(clips[0])?'owner.stand':'owner.idle.S'}
    })
  })),
  clothing:manifest.characterKit.map(({cell,itemId,label},i)=>({cell,itemId,label,frames:equipment[i]})),
  environment:manifest.tileKit.map(({cell,label},i)=>({cell,label,frames:tiles[i]})),
  contacts:manifest.contacts.map(({cell,label},i)=>{
    const [clip,frame,anchor,target,other]=contacts[i]
    return {cell,label,clip,frame,anchor,target,other,triggerMs:C[clip].ms.slice(0,C[clip].frames.indexOf(frame)).reduce((a,b)=>a+b,0)}
  })
}
fs.writeFileSync(path.join(__dirname,'index.json'),JSON.stringify(index,null,2)+'\n')
