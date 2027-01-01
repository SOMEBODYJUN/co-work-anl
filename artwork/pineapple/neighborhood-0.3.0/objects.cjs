// Logical sprite specifications, keyed by board order in the approved manifest.
const {grid,put,split,masked,idOf:I,entries,clip}=require('./textures.cjs')
function batch(sheet,specs,group='objects') {
  for(const [i,id,w,h,info={},opt={}] of specs) put(id,sheet(i,w,h,opt),info,group)
}
const home=grid('home',6)
batch(home,[
  [1,I(0),34,52,{handle:[25,27]}],[2,I(0,'open'),38,55,{handle:[16,31]}],
  [3,I(1),34,52,{handle:[25,27]}],[4,I(1,'flap'),34,52,{handle:[17,36]}],[5,I(1,'open'),39,55,{handle:[17,31]}],
  [6,I(3),8,12,{handle:[4,9]}],
  [7,I(4),40,48],[8,I(4,'open'),49,48],[9,I(4,'empty'),49,48],
  [10,I(5),44,44],[11,'book',10,12],[12,'book.open',17,12],
  [13,I(6),62,39],[14,I(6,'half'),62,39],[15,I(6,'open'),62,39],[16,I(11),34,29],
  [17,I(10),16,18],[18,I(10,'on'),16,18],
  [19,I(7),62,36,{seat:[31,24]}],[20,I(7,'pressed'),62,36,{seat:[39,24]}],
  [21,I(9),30,13,{water:[9,4],food:[21,4]}],[22,I(9,'empty'),30,13,{water:[9,4],food:[21,4]}],
  [23,I(13),32,30],[24,I(13,'wet'),32,30]
])
function composite(id,base,other,select,description) {
  const {img,info,group}=entries.get(base),second=entries.get(other).img
  const buf=img.buf.map((v,i)=>select(i%img.w,Math.floor(i/img.w))?second.buf[i]:v)
  put(id,{...img,buf,origin:{layers:[base,other],mask:description}},info,group)
}
composite(I(9,'water'),I(9,'empty'),I(9),(x,y)=>x<15&&y<8,'water well')
composite(I(9,'food'),I(9,'empty'),I(9),(x,y)=>x>=15&&y<8,'food well')
composite(I(10,'dim'),I(10),I(10,'on'),(x,y)=>y>6,'lower half of dome')
const hall=grid('hall',6)
batch(hall,[
  [1,I(14),34,48],[2,I(14,'open'),36,48,{handle:[24,30]}],
  [3,I(18),10,7],[4,I(18,'open'),14,17],[5,I(15),37,45],[6,I(15,'overlay'),34,35,{pivot:[17,17]}],
  [7,I(16),35,52],[8,I(16,'open'),35,52],
  [9,I(20),41,32],[10,I(20,'brake'),41,32],
  [11,I(23),43,34,{handle:[40,3]}],[12,I(23,'loaded'),43,34,{handle:[40,3]}],
  [13,I(19),48,18],[14,I(24),38,38],[15,I(21,'join'),50,39],[16,I(21),50,39],
  [17,I(22),50,24,{seat:[25,10]}],[18,I(22,'pressed'),50,24,{seat:[25,11]}]
])
const neighbor=I(17)
batch(hall,[
  [19,neighbor,20,39,{dir:'S',hand:[6,27]}],[20,neighbor+'.east',18,39,{dir:'E',hand:[10,27]}],
  [21,neighbor+'.giveE',26,39,{dir:'E',hand:[23,19],ax:10}],
  [22,neighbor+'.west',18,39,{dir:'W',hand:[8,27]}],[23,neighbor+'.give',26,39,{dir:'W',hand:[3,19],ax:16}],
  [24,neighbor+'.north',20,39,{dir:'N',hand:[3,27]}]
],'actors')
clip('neighbor.give.W',[neighbor+'.west',neighbor+'.give'],[140,480])
clip('neighbor.give.E',[neighbor+'.east',neighbor+'.giveE'],[140,480])
const court=grid('court',6)
const mesh=test=>({key:[219,207,185,test]})
batch(court,[
  [1,I(31),46,39,{},mesh((x,y)=>x>9&&x<37&&y>8&&y<32)],
  [2,I(31,'open'),43,39,{},mesh((x,y)=>x>9&&x<30)],
  [3,I(32),49,46,{handle:[41,36]}],[4,I(32,'free'),49,46,{handle:[41,18]}],
  [5,I(32,'open'),37,44,{ax:24}],[6,I(33),69,49],
  [7,I(34),66,28,{opening:[33,21]}],
  [8,I(35),42,37,{pocket:[21,28]},mesh((x,y)=>x>5&&x<37)],
  [9,I(35,'pull'),42,37,{pocket:[21,28]},mesh((x,y)=>x>5&&x<37)],
  [10,I(36),34,25],[11,I(36,'open'),34,39,{pocket:[17,22]}],
  [12,I(41),64,12],[13,I(37),54,46],[14,I(37,'outer'),54,48],[15,I(37,'inner'),54,46],
  [16,I(38),54,14],[17,I(38,'corner'),48,28],
  [18,I(39),55,40,{seat:[27,29]},mesh((x,y)=>x>5&&x<50&&y>6&&y<24)],
  [19,I(40),17,10],[20,I(40,'one'),17,10],[21,'chalk',6,5],
  [22,I(42),9,9],[23,I(43),9,9],[24,I(43,'pressed'),10,7]
])
const kennels=grid('kennels',4,3)
batch(kennels,[
  [1,'P36',64,49,{opening:[20,31],seat:[20,34]}],[2,'P36.open',68,51,{opening:[20,33],seat:[20,36]}],
  [3,'P36.empty',68,51,{opening:[20,33],seat:[20,36]}],[4,'P36.pad',22,9],
  [5,I(8),48,28,{seat:[24,16]}],[6,I(8,'pressed'),48,25,{seat:[24,14]}],
  [7,I(8,'turn'),32,30,{seat:[16,16]}],[8,'P37.rim',46,13],
  [9,'P42',64,45,{opening:[32,31],seat:[32,34]}],[10,'P42.closed',64,45],[11,'P42.fold',25,16],[12,'P42.awning',45,14]
])
const gear=grid('gear',6)
batch(gear,[
  [1,'P01',20,16],[2,'P05',19,20],[3,'P10',10,25,{hand:[7,3]}],[4,'P10.open',38,35,{hand:[21,32]}],
  [5,'P22',12,8],[6,'P24',16,17],[7,'P19',19,12],[8,'P26',14,13],[9,I(12),9,23,{loop:[4,3]}],
  [10,'P14.scoop',9,13],[11,'P14.bag',10,11],[12,'P14',8,15],[13,'P29',13,15],[14,'P29.open',16,15],
  [15,'P35',8,15],[16,'P35.pour',14,15],[17,I(2),48,28],[18,I(2,'flip'),48,28],
  [19,'P40',15,12],[20,'P40.wet',17,16],[21,'P39',32,34],[22,'P41',48,48],[23,'P41.open',48,51],[24,'P42.roll',20,13]
])
const garden=grid('garden')
batch(garden,[
  [1,'prop.column',18,58],[2,'prop.arch',82,60],[3,'prop.eave',64,21],[4,'prop.drain',16,49],
  [5,'prop.tree',102,95],[6,'prop.bush',39,18],[7,I(30),66,31],[8,'prop.tuft',11,6],
  [9,I(25),23,17],[10,I(29),10,8],[11,I(29,'flip'),10,8],[12,'prop.root',44,27],
  [13,I(26),53,30,{seat:[27,19]}],[14,I(27),98,64],[15,'prop.fence',58,38],[16,'prop.bumper',49,24]
],'landscape')
const tile=grid('tiles')
const tiles='wood wall trim brick stone eave dirt edge grass court red mesh felt wet masonry birch'.split(' ')
tiles.forEach((name,i)=>{
  const opt=name==='mesh'?mesh(()=>true):{}
  opt.inset=name==='eave'?[22,0,22,0]:[5,4,5,4]
  put('tile.'+name,tile(i+1,16,16,opt),{},'landscape')
})

const effects=grid('effects',6)
batch(effects,[
  [1,'P26.open',6,7],[2,'P26.clip',4,7],[3,'P26.loop',7,7],[4,'P22.ring',5,4],
  [5,'fx.drop',5,7],[6,'fx.food',10,6],[7,'fx.print',6,6],[8,'fx.puddle',15,9],
  [9,I(2,'wet'),48,28],[10,I(2,'flipWet'),48,29],[11,I(40,'empty'),17,9],[12,'fx.chalk',6,5],
  [13,'P40.fold',15,12],[14,'P40.0',16,16],[15,'P40.1',16,16],[16,'P40.2',16,16],
  [17,'P40.3',16,16],[18,'P40.4',16,16],[19,'fx.shadow',18,5],
  [20,'fx.waste',9,7],[21,'fx.bag',10,13],[22,I(13,'full'),32,28],
  [23,'prop.plant',16,19],[24,'prop.pin',5,11]
])
composite(I(4,'coat'),I(4,'empty'),I(4,'open'),(x,y)=>x<28&&y>=10&&y<=39,'left rail')
composite(I(4,'umbrella'),I(4,'empty'),I(4,'open'),(x,y)=>x>=28&&y>=10&&y<=39,'right rail')
// Water and food use independent reveal masks. Near rims do not move with contents.
for(let water=0;water<5;water++) for(let food=0;food<5;food++){
  composite(I(9,water+'.'+food),I(9,'empty'),I(9),(x,y)=>{
    const amount=x<15?water:food
    return amount===4||amount>0&&y>=7-amount&&y<=7
  },'well levels '+water+'/'+food)
}

const fixtures=grid('fixtures')
batch(fixtures,[
  [1,'P39.empty',32,32],[2,'P39.umbrella',32,32],[3,I(13,'coat'),32,30],[4,I(13,'umbrella'),32,30],
  [5,'P41.empty',48,51],[6,'P33',30,13],[7,'P.foamRack',25,18],[8,I(5,'taken'),44,44],
  [9,I(15,'map'),37,45],[10,'prop.threshold',32,10],[11,'prop.plate',26,10],[12,'prop.masonry',48,38],
  [13,'prop.wall',48,38],[14,'prop.grass',32,19],[15,I(38,'pressed'),54,14],[16,'prop.circle',21,17]
])
// Layers share an origin. Recombining the masks must recover the entire cut.
for(const [id,imgSpec] of [...entries]){
  if(!['objects','landscape'].includes(imgSpec.group)||id.startsWith('tile.'))continue
  let {img:{w,h}}=imgSpec
  const index=Array.from({length:44},(_,n)=>n).find(n=>I(n)===id||id.startsWith(I(n)+'.'))
  const ratios={0:.9,1:.9,2:.9,3:.69,4:.86,5:.84,6:.84,7:.80,8:.65,9:.61,10:.68,11:.71,12:.76,13:.76,
    14:.70,15:.81,16:.88,18:.71,19:.59,20:.75,21:.66,22:.55,23:.53,24:.56,25:.7,26:.70,27:.69,29:.65,
    30:.57,31:.84,32:.78,33:.76,34:.49,35:.75,36:.61,37:.48,38:.68,39:.79,40:.65,41:.5,42:.7,43:.72}
  const row=Math.floor(h*(ratios[index]??(id==='prop.tree'?.63:.8)))
  if(index===8)split(id,(x,y)=>y>=row||((x<4||x>=w-4)&&y>=row-3),'padded lip and side returns')
  else if(index===7)split(id,(x,y)=>(y>=row&&(x<15||x>=w-15))||(y>h*.32&&(x<9||x>=w-9)),'seat fascia and both arms')
  else if(index===34)split(id,(x,y)=>y<row||x<17||x>w-17,'arch lintel and cheeks')
  else if(index===21)split(id,(x,y)=>x>w*.7,'column and separate tail')
  else if(index===35)split(id,(x,y,v)=>y>=row||(x>6&&x<w-6&&v>=0),'rope net over ball')
  else if(index===17)split(id,(x,y)=>y>=row&&x>3&&x<w-3,'lower edge under letter')
  else if(index===15&&id===I(15))split(id,(x,y)=>Math.abs(x-18)<=2&&Math.abs(y-22)<=2,'centre pin')
  else if(index===26||index===22||index===39)split(id,(x,y)=>y>=row&&(x<w*.26||x>=w*.74),'outside of rail and legs, clear feet')
  else if(id==='prop.tree')split(id,(x,y)=>y<row,'canopy')
  else if(id==='P42')split(id,(x,y)=>y<15||y>=h-6||x<15||x>49,'awning, threshold and canvas sides')
  else if(id.startsWith('P36')&&!id.endsWith('.pad'))split(id,(x,y)=>y<20||y>=h-10||x<8||x>30,'portal, rim and hatch')
  else if(index!==undefined||['P42','P41','P41.open','P39','prop.arch','prop.column','prop.bush'].includes(id))
    split(id,(x,y)=>y>=row,'front edge y >= '+row)
}
// Isolate the neighbour's palm so it can close over the letter. The cat's
// lower legs can pass behind the front rail of a bench without hiding its tail.
for(const name of [I(17),I(17,'east'),I(17,'west'),I(17,'give'),I(17,'giveE'),I(17,'north')]) {
  const [hx,hy]=entries.get(name).info.hand
  split(name,(x,y)=>Math.abs(x-hx)<=2&&Math.abs(y-hy)<=2,'near palm around envelope')
}
split(I(28),(x,y)=>y>=9,'paws behind bench rail')
