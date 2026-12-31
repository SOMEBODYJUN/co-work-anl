const puppeteer=require("./HarnessKit/node_modules/puppeteer");
const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
(async()=>{
  if(process.env.GITHUB_ACTIONS!=="true") throw Error("CI only");
  let browser;
  for(let i=0;i<60&&!browser;i++){
    try{browser=await puppeteer.connect({browserURL:"http://127.0.0.1:9394",defaultViewport:null})}
    catch{await sleep(500)}
  }
  if(!browser) throw Error("Isolated WebView2 unavailable");
  try{
    const target=await browser.waitForTarget(t=>t.type()==="page"&&t.url().includes("tauri.localhost"));
    const page=await target.page();
    page.on("pageerror",e=>console.log(e.message));
    const btn='button[aria-label="打开 Gopeed"]';
    try { await page.waitForSelector(btn,{timeout:15000}) }
    finally { await page.screenshot({path:"smoke/harnesskit.png"}) }
    await page.click(btn);
    await sleep(900);
    await page.screenshot({path:"smoke/after-click.png"});
  } finally {await browser.disconnect()}
})().catch(e=>{console.error(e);process.exit(1)});
