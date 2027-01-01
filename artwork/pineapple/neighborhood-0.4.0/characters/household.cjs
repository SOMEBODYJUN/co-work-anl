// Kneel, clip and towel, easel-height tools, door and sitting poses. Each point is
// measured against the illustrated tool, so the game can attach liquid or a lead
// to the spout or D-ring without having to guess an offset from a generic hand.
module.exports=({load,action,person})=>{
  const kneel=load('owner-kneel'),life=load('owner-live'),pour=load('owner-serve')
  const lowJ=[
    [43,54,165,46,125,76,8],[57,74,162,53,133,66,8],
    [60,126,140,61,131,70,9,{clip:[154,157],otherHand:[145,125],tool:'clip'}],
    [56,153,111,60,132,75,7,{palm:[160,114],otherHand:[78,161]}],
    [96,80,162,96,126,60,8],[76,51,161,77,132,58,9],
    [113,42,142,113,132,92,6,{clip:[14,158],otherHand:[21,126],tool:'clip'}],
    [126,29,103,122,126,111,7,{palm:[25,109],otherHand:[104,158]}],
    [52,90,153,48,120,79,11,{toolTip:[121,123],tool:'P40'}],
    [54,106,124,54,121,70,7,{toolTip:[157,102],tool:'P40'}],
    [50,127,171,61,113,117,12,{otherHand:[161,167],palm:[139,180]}],
    [46,83,172,51,120,95,7,{toolTip:[123,205],otherHand:[163,138],tool:'P14',ay:205}],
    [97,56,155,93,121,67,8,{toolTip:[25,124],tool:'P40'}],
    [124,75,123,120,125,101,6,{toolTip:[26,103],tool:'P40'}],
    [134,50,170,128,114,65,10,{otherHand:[24,165],palm:[41,180]}],
    [151,46,147,139,116,100,7,{toolTip:[13,192],otherHand:[119,155],tool:'P14'}]
  ]
  const liveJ=[
    [63,172,101,80,114,108,9,{palm:[181,100]}],
    [69,132,44,69,113,55,9,{palm:[138,36]}],
    [124,130,127,83,120,63,10,{otherHand:[150,119]}],
    [68,123,91,68,123,57,7,{toe:[173,111]}],
    [127,14,98,98,117,83,9,{palm:[5,97]}],
    [72,15,39,74,108,99,10,{palm:[10,30]}],
    [50,41,124,89,119,119,10,{otherHand:[24,122]}],
    [114,63,96,110,117,119,7,{toe:[8,111]}],
    [105,20,106,103,125,103,9,{palm:[10,105]}],
    [60,103,144,60,122,58,7,{seat:[60,162]}],
    [59,83,149,59,122,58,7,{seat:[59,161]}],
    [60,94,143,60,123,59,8,{seat:[60,161],tool:'book',toolTip:[60,118]}],
    [65,75,132,63,129,62,8,{tool:'letter',toolTip:[117,115]}],
    [58,111,116,58,125,59,9,{tool:'letter',toolTip:[155,99]}],
    [60,48,133,62,131,71,8,{tool:'letter',toolTip:[6,116]}],
    [112,48,115,111,126,109,9,{tool:'letter',toolTip:[4,98]}]
  ]
  const serveJ=[
    [63,81,155,58,134,64,9],[63,81,155,58,134,64,9],
    [63,103,137,58,134,64,9],[63,96,148,58,134,64,9],
    [77,47,152,83,136,80,11],[75,50,150,82,136,80,11],
    [104,66,136,110,136,109,11],[96,65,147,103,136,102,11],
    [63,79,157,58,134,64,9],[63,81,156,58,134,64,9],
    [63,101,137,58,134,64,9],[63,95,145,58,134,64,9],
    [84,57,153,90,135,88,11],[84,58,153,90,135,88,11],
    [110,74,135,116,135,114,11],[108,73,141,114,135,112,11]
  ]
  const tips=[
    [106,116],[113,121],[163,141],[148,175],
    [27,114],[21,119],[11,140],[15,169],
    [107,109],[113,115],[164,138],[155,177],
    [30,107],[33,118],[15,131],[16,170]
  ]
  const side=i=>i%8<4?'E':'W'
  const low=lowJ.map((j,i)=>kneel(i+1,'owner.contact.'+(i+1),side(i),1.75/267,person(...j)))
  const live=liveJ.map((j,i)=>life(i+1,'owner.pose.'+(i+1),i<8?side(i):i<12?'S':i<14?'E':'W',
    1.75/(i>=9&&i<=11?265:224),person(...j)))
  const serve=serveJ.map((j,i)=>pour(i+1,'owner.serve.'+(i+1),side(i),1.75/267,
    person(...j,{tool:i<8?'P35':'P29',toolTip:tips[i]})))
  for(const dir of ['E','W']){
    const k=dir==='E'?0:4,rest='owner.'+dir+'.0'
    const [bend,crouch,clip,pet]=low.slice(k,k+4)
    const [fold,towel,pad,scoop]=low.slice(k+8,k+12)
    const [push,reach,pull,kick]=live.slice(k,k+4)
    const [letter,give]=live.slice(k/2+12,k/2+14)
    const [closed,opened,level,tilt]=serve.slice(k,k+4)
    const [food,bag,tip,empty]=serve.slice(k+8,k+12)
    const act=(name,...args)=>action('owner.'+name,dir,...args)
    act('reach',[rest,'owner.'+dir+'.2',reach],[85,108,358],false,2,'palm')
    act('push',[rest,'owner.'+dir+'.1',push],[105,99,344],false,2,'palm')
    act('pull',[rest,push,pull],[102,167,291],false,2,'hand')
    act('crouch',[rest,bend,crouch],[95,127,408])
    act('lower',[bend,crouch,pad],[130,135,388],false,2,'palm')
    act('stand',[crouch,bend,rest],[122,143,148])
    act('kick',[rest,'owner.'+dir+'.6',kick,'owner.'+dir+'.1',rest],[102,104,161,108,126],false,2,'toe')
    act('clip',[bend,crouch,clip],[120,183,443],false,2,'clip',true)
    act('release',[clip,crouch,bend,rest],[260,142,126,119],false,0,'clip',true)
    act('pet',[bend,crouch,pet],[99,195,540],false,2,'palm')
    act('pad',[bend,crouch,pad,crouch],[105,133,404,170],false,2,'palm')
    act('wipe',[bend,fold,towel,fold,towel],[95,145,260,123,286],false,2,'toolTip',true)
    act('cleanup',[bend,crouch,pad,scoop],[100,132,147,453],false,3,'toolTip',true)
    act('pour',[bend,closed,opened,level,tilt],[120,125,142,161,457],false,4,'toolTip',true)
    act('feed',[bend,food,bag,tip,empty],[115,130,158,171,440],false,4,'toolTip',true)
    act('letter',[rest,letter,give],[120,188,455],false,2,'toolTip',true)
    act('receive',[rest,give,letter],[108,300,394],false,1,'toolTip',true)
  }
  const [reach,lower,sit,book]=live.slice(8,12)
  action('owner.reach','S',['owner.S.0',reach],[122,344],false,1,'palm')
  action('owner.sit','S',['owner.S.0',lower,sit],[115,221,995],false,2,'seat')
  action('owner.rise','S',[sit,lower,'owner.S.0'],[191,211,138],false,0,'seat')
  action('owner.read','E',[sit,book],[121,967],false,1,'toolTip',true)
  action('owner.read','S',[sit,book],[121,967],false,1,'toolTip',true)
}
