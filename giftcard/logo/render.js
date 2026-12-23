// Uso: cd giftcard/logo && node render.js   -> logo-cenzia-blanco.png / logo-cenzia-negro.png (fondo transparente)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const [n,c,iso] of [['blanco','#ffffff','../isotipo-blanco.png'],['negro','#0d161f','../isotipo-negro.png']]){
 const p=await b.newPage({viewport:{width:1700,height:500}});
 await p.goto('file://'+path.resolve('lockup.html'));
 await p.evaluate(([c,iso])=>{document.body.style.setProperty('--c',c);document.getElementById('i').src=iso},[c,iso]);
 await p.waitForTimeout(1500);
 await p.locator('body').screenshot({path:`logo-cenzia-${n}.png`,omitBackground:true});await p.close();}
await b.close();console.log('ok')})();
