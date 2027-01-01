// Street actors. The tabby and neighbour have their own art and different physical
// scale; the paper passes between the extended wrists rather than their shoes.
module.exports=({load,cardinal,diagonal,walk,action,person,frames,sheets,clip})=>{
  function catPoints(d,ax,by,hx,hy,nx,ny,px,py,extra={}){
    return {dir:d,ax,body:[ax,by],head:[hx,hy],nose:[nx,ny],paw:[px,py],...extra}
  }
  const catJ={
    E:[143,100,223,9,262,50,195,198],W:[137,104,43,9,8,48,77,198],
    S:[49,116,49,19,49,68,65,220],N:[49,123,49,21,49,43,65,215],
    SE:[131,106,215,12,232,66,171,205],SW:[128,103,47,12,31,62,89,196],
    NE:[144,109,203,11,244,47,190,206],NW:[114,110,56,11,17,47,65,205]
  }
  for(const [suffix,dirs]of [['card',cardinal],['diag',diagonal]]){
    const cat=load('cat-'+suffix)
    for(const [r,d]of dirs.entries()){
      const ids=[0,1,2,3].map(i=>cat(4*r+i+1,'cat.'+d+'.'+i,d,.5/216,catPoints(d,...catJ[d])))
      walk('cat',d,ids)
    }
  }
  frames['SLOT7.W005.focus']={...frames['cat.E.0']}
  sheets[frames['cat.E.0'].file].count++
  const play=load('cat-pose')
  const poses=[
    [131,85,203,15,258,64,181,131],[133,96,222,11,275,50,219,122,{ay:225}],
    [160,96,222,12,260,46,300,76,{ay:241}],[154,88,238,11,277,50,216,159],
    [148,88,48,14,11,65,84,130],[141,97,53,12,10,51,65,118,{ay:232}],
    [158,99,79,13,50,46,13,85,{ay:241}],[153,88,53,9,18,50,84,150],
    [95,123,127,13,160,48,111,193],[157,71,245,9,285,50,207,118],
    [145,94,220,12,269,51,277,164],[130,84,202,42,240,83,149,182],
    [93,117,64,15,18,52,71,197],[146,74,58,14,14,54,85,117],
    [146,92,64,14,18,53,22,163],[132,93,62,46,18,85,100,181]
  ]
  for(const d of ['E','W']){
    const rest='cat.'+d+'.0'
    const [down,push,leap,land,sit,low,side,arch]=[0,1,2,3,8,9,10,11].map(i=>{
      const j=i+(d==='E'?0:4)
      return play(j+1,'cat.pounce.'+d+'.'+(i+1),d,.5/216,catPoints(d,...poses[j]))
    })
    action('cat.attack',d,[rest,down,push,leap,land,rest],[112,135,95,137,125,145],false,3,'paw')
    action('cat.dodge',d,[rest,arch,low,side,land,rest],[85,125,135,120,107,160],false,3,'body')
    action('cat.sit',d,[rest,low,sit],[105,132,780])
  }
  const transit=load('neighbor'),mail=load('neighbor-give')
  const wrists=[
    [63,32,161],[62,16,143],[59,22,152],[58,20,139],
    [57,89,156],[61,106,132],[60,100,142],[61,105,134],
    [56,21,152],[64,14,126],[61,17,141],[63,17,127],
    [64,92,153],[62,108,137],[62,100,141],[63,107,137]
  ]
  for(const [r,d]of diagonal.entries()){
    const ids=[0,1,2,3].map(i=>{
      const k=r*4+i,[ax,hx,hy]=wrists[k]
      return transit(k+1,'neighbor.'+d+'.'+i,d,1.68/222,person(ax,hx,hy,ax,124,ax,8))
    })
    walk('neighbor',d,ids)
  }
  frames['SLOT7.W002.focus']={...frames['neighbor.SW.0']}
  sheets[frames['neighbor.SW.0'].file].count++
  const arms=[
    [63,168,99,76,113,90,11],[74,141,41,76,109,64,8],
    [126,145,122,83,117,66,10],[75,125,85,87,120,70,9,{toe:[172,116]}],
    [133,17,96,103,118,81,10],[81,16,36,85,113,103,9],
    [53,44,121,96,118,120,9],[112,63,91,103,119,110,9,{toe:[9,115]}],
    [73,62,152,73,126,68,9],[81,91,138,79,126,72,9],
    [79,71,138,77,128,70,9,{tool:'letter',toolTip:[118,126]}],
    [62,116,125,62,127,57,8,{tool:'letter',toolTip:[159,112]}],
    [49,58,154,48,128,58,9],[43,34,139,44,126,57,9],
    [61,53,138,63,129,77,9,{tool:'letter',toolTip:[10,125]}],
    [111,48,122,111,127,117,10,{tool:'letter',toolTip:[6,114]}]
  ]
  for(const dir of ['E','W']){
    const [push,reach,pull,kick,rest,empty,letter,give]=[0,1,2,3,8,9,10,11].map(i=>{
      const j=i+(dir==='E'?0:4)
      return mail(j+1,'neighbor.contact.'+(j+1),dir,1.68/222,person(...arms[j]))
    })
    clip('neighbor.give.'+dir,[rest,letter,give,empty,rest],[120,188,455,138,106],false,2,'toolTip',true)
    clip('neighbor.receive.'+dir,[rest,empty,give,letter,rest],[108,200,300,394,124],false,2,'toolTip',true)
    clip('neighbor.push.'+dir,[rest,empty,push,empty,rest],[100,113,244,126,99],false,2,'hand')
    clip('neighbor.pull.'+dir,[rest,reach,pull,empty,rest],[100,113,244,126,99],false,2,'hand')
    clip('neighbor.kick.'+dir,[rest,kick,rest],[132,182,129],false,1,'toe')
  }
  // Empty hands for the separate letter state supplied by the scene compositor.
  frames['SLOT7.W002.focus.give']={...frames['neighbor.contact.14']}
  sheets[frames['neighbor.contact.14'].file].count++
}
