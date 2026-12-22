// Uso: cd giftcard && node pdf.js tarjeta-120kcenzia.html tarjeta-120kcenzia.pdf   (PDF de una página, 1080 x 1080 px)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [src,out]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.goto('file://'+path.resolve(src));await p.waitForTimeout(1500);
await p.pdf({path:out,width:'1080px',height:'1080px',printBackground:true,pageRanges:'1'});await b.close();console.log('ok',out)})();
