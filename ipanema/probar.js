// Prueba estilo.min.css sobre la vista previa del borrador, sin subir nada. Uso: node probar.js <carpeta de salida>
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const css=fs.readFileSync(path.join(__dirname,'estilo.min.css'),'utf8'),out=process.argv[2],local=!process.argv.includes('--subido');
const T='theme_installation_id=14927958',B='https://www.cenziadecants.com';
(async()=>{const b=await chromium.launch();
const ver=async(n,u,o)=>{const p=await b.newPage(o);await p.goto(B+u+'?'+T,{waitUntil:'load',timeout:45000});
 if(local)await p.evaluate(css=>{document.querySelectorAll('style').forEach(s=>{if(s.textContent.includes('.js-product-discount-container{display'))s.textContent=css})},css);
 await p.evaluate(()=>document.querySelectorAll('.draft-bar,.js-notification-cookie-private').forEach(e=>e.remove()));await p.waitForTimeout(1500);
 await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,200))}scrollTo(0,0)});await p.waitForTimeout(900);
 console.log(n,await p.evaluate(()=>'ancho '+document.documentElement.scrollWidth+'/'+innerWidth));
 await p.screenshot({path:`${out}/${n}.png`,fullPage:true});await p.evaluate(()=>scrollTo(0,900));await p.waitForTimeout(500);await p.screenshot({path:`${out}/${n}-scroll.png`});await p.close()};
const d={viewport:{width:1440,height:900}},m={viewport:{width:390,height:844},isMobile:true,hasTouch:true};
await Promise.all([ver('d-home','/',d),ver('m-home','/',m),ver('d-cat','/extracto/',d),ver('m-dec','/decants-originales/',m),ver('m-gift','/gift-cards-1hcpf/',m),ver('m-cat','/extracto/extractos-individuales/',m)]);
await b.close()})();
