// These rows share the lighting and body landmarks of the stance sheet. Independently
// painted swing feet and wrists, registered to the planted foot in each of eight views.
module.exports=({load,clip,person,dog,dogWalk,cardinal,diagonal})=>{
  const wrists={
    S:[[60,24,144],[60,23,150],[60,25,140],[60,25,145]],
    E:[[58,86,137],[56,53,156],[55,27,148],[60,95,139]],
    N:[[56,18,145],[56,17,140],[56,20,138],[56,17,140]],
    W:[[54,75,154],[61,102,149],[54,91,151],[55,96,148]],
    SE:[[55,17,156],[55,14,156],[56,14,144],[57,13,145]],
    NE:[[54,92,145],[54,97,127],[58,105,124],[60,114,124]],
    NW:[[54,15,151],[65,14,124],[60,13,132],[64,14,128]],
    SW:[[56,93,153],[56,102,138],[59,104,142],[60,106,137]]
  }
  const paws={
    S:[[47,176],[54,214],[81,158],[49,181]],
    E:[[157,192],[220,191],[152,191],[224,191]],
    N:[[48,172],[52,174],[55,183],[48,172]],
    W:[[75,167],[38,189],[81,168],[40,193]],
    SE:[[120,174],[185,184],[131,153],[182,184]],
    NE:[[132,187],[184,185],[137,157],[182,169]],
    NW:[[59,186],[33,182],[63,158],[35,161]],
    SW:[[87,182],[39,182],[95,153],[27,179]]
  }
  // Drawing index within the two strips. Keep the approach, full extension, weight
  // transfer and pickup in order; the artist's contact poses differ by direction.
  const gait={
    owner:{
      S:[0,5,1,3,7,6,2,4],E:[0,6,1,5,2,4,3,7],W:[0,6,1,5,2,4,3,7],N:[0,4,6,2,5,1,7,3],
      SE:[0,2,1,3,7,5,4,6],SW:[0,2,1,3,7,5,4,6],NE:[0,4,5,1,7,3,2,6],NW:[0,4,5,1,7,3,2,6]
    },
    dog:{
      S:[0,4,7,3,5,1,6,2],E:[0,4,1,5,2,6,7,3],W:[0,4,1,5,2,6,7,3],N:[0,6,4,2,7,1,5,3],
      SE:[0,4,2,6,7,3,5,1],SW:[0,4,2,6,7,3,5,1],NE:[0,4,5,1,2,6,3,7],NW:[0,4,5,1,2,6,3,7]
    }
  }
  for(const [kind,dirs] of [['card',cardinal],['diag',diagonal]]){
    const man=load('owner-'+kind+'-step'),pup=load('dog-'+kind+'-step')
    for(const [r,d] of dirs.entries()){
      for(let i=0;i<4;i++){
        const [ax,x,y]=wrists[d][i],cell=4*r+i+1
        man(cell,'owner.'+d+'.'+(i+4),d,1.75/222,person(ax,x,y,ax,122,ax,10))
        pup(cell,'dog.'+d+'.'+(i+4),d,1/202,dog(d,...dogWalk[d][i].slice(0,8),...paws[d][i]))
      }
      for(const who of ['dog','owner']){
        const ids=gait[who][d].map(i=>who+'.'+d+'.'+i)
        const key=n=>who+'.'+n+'.'+d
        clip(key('start'),[ids[0],ids[1],ids[2]],[75,92,85])
        clip(key('walk'),ids,who==='dog'?[76,75,80,70,76,75,80,70]:[90,86,96,84,90,86,96,84],true)
        clip(key('stop'),[ids[6],ids[7],ids[0]],[76,98,182])
        clip(key('turn'),[ids[1],ids[0],ids[4]],[58,65,58])
        if(who==='owner'||!['E','W'].includes(d))clip(key('run'),ids,who==='dog'?47:59,true)
      }
    }
  }
}
