// Remake the original artwork only. The Windows editor uses the supplied media directly.
const {chromium}=require('playwright');
const {spawn}=require('node:child_process');
const {once}=require('node:events');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
(async()=>{
 const [dir,ffmpeg,browserExe,mode]=process.argv.slice(2);
 const browser=await chromium.launch({executablePath:browserExe||undefined,headless:true});
 try{
  fs.mkdirSync(dir,{recursive:true});
  const page=await browser.newPage();
  await page.goto(pathToFileURL(path.resolve(__dirname,'post.html')).href+'?still');
  const frame=async(t,b=false,ref=false)=>Buffer.from(await page.evaluate(([t,b,r])=>{
    draw(t,b,r);return harbor.toDataURL('image/png').split(',')[1]
  },[t,b,ref]),'base64');
  fs.writeFileSync(path.join(dir,'REF-C07.png'),await frame(0,false,true));
  for(const [name,offset,b] of [['S010-A',0,false],['S020-A',4,false],['S030-A',8,false],['S020-B',4,true]]){
   if(mode==='proof'){
    for(let i=0;i<=3;i++)fs.writeFileSync(path.join(dir,name+i+'.png'),await frame(offset+i,b));
    continue;
   }
   const proc=spawn(ffmpeg,['-hide_banner','-loglevel','error','-nostdin','-framerate','24','-f','image2pipe','-vcodec','png','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-preset','fast','-threads','2','-crf','15','-an','-movflags','+faststart','-y',path.join(dir,name+'.mp4')],{stdio:['pipe','ignore','inherit']});
   const finish=once(proc,'close');
   for(let i=0;i<96;i++)if(!proc.stdin.write(await frame(offset+i/24,b)))await once(proc.stdin,'drain');
   proc.stdin.end();
   if((await finish)[0])throw Error('FFmpeg failed: '+name);
   console.log(name);
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)})
