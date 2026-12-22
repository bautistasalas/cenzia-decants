// Uso: cd giftcard && node render.js gift-card.html gift-card-120000.png
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [src,out]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:1});
await p.goto('file://'+path.resolve(src));await p.waitForTimeout(1500);
await p.screenshot({path:out,clip:{x:0,y:0,width:1080,height:1080}});await b.close();console.log('ok',out)})();
