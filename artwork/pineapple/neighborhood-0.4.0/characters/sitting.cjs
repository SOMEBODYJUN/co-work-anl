// The compressed left cushion is at y=102 in the sofa crop. The last opaque
// wooden foot reaches y=180, above the translucent bleed. The actor stands on
// that same floor even when the knees bend or an open book masks the torso.
module.exports=({load,person})=>{
  const pose=load('owner-sitting',3,4)
  const supportHeight=(180-102)*.0069
  const shin=116
  const scale=supportHeight/shin
  // Row order follows the model painting. Each column gives centre of gravity,
  // left and right hand, and centre of the upper torso. Shoe baseline is the
  // lower edge of the last solid pixel, immediately before the soft PNG fringe.
  const groups=[
    ['',345,[[85,140,198,26,198,162],[85,121,205,48,205,162],[86,137,198,34,198,162]]],
    ['.P01',346,[[84,143,201,26,201,165],[84,120,204,48,204,165],[86,137,199,34,199,165]]],
    ['.P05',350,[[86,142,204,26,204,168],[85,122,209,47,209,168],[86,137,204,34,204,168]]],
    ['.home',350,[[86,142,198,26,198,165],[85,121,201,46,201,165],[86,137,198,34,198,165]]]
  ]
  const keys=['owner.pose.10','owner.pose.11','owner.pose.12']
  for(const [r,[suit,ay,points]] of groups.entries()){
    for(const [column,[ax,hx,hy,fx,fy,by]] of points.entries()){
      const book=column===2?{tool:'book',toolTip:[ax,by+5]}:{}
      const joints=person(ax,hx,hy,ax,by,ax,11,{ay,seat:[ax,ay-shin],otherHand:[fx,fy],...book})
      pose(3*r+column+1,keys[column]+suit,'S',scale,joints)
    }
  }
  return keys
}
