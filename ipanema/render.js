// Fotos del banner del borrador Ipanema, sin texto (el texto se edita en el panel).
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
await Promise.all(['prive','decants'].flatMap(k=>[['d',1920,860],['m',1080,1620]].map(async([f,w,h])=>{
 const p=await b.newPage({viewport:{width:w,height:h}});
 await p.goto('file://'+path.join(__dirname,'hero.html')+`?k=${k}&f=${f}`,{waitUntil:'load'});await p.waitForTimeout(400);
 await p.screenshot({path:path.join(__dirname,`hero-${k}-${f==='d'?'computadora':'celular'}.jpg`),type:'jpeg',quality:90});})));
await b.close()})();
