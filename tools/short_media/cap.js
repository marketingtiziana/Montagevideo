const { chromium } = require('playwright');
// usage: node cap.js URL OUT "needle" [vw] [vh]  -> scrolls needle to ~40% of viewport, prints bbox of needle
(async()=>{
 const [url,out,needle,vw,vh]=process.argv.slice(2);
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:+vw||1080,height:+vh||1350},deviceScaleFactor:2,locale:'fr-FR'});
 try{ await p.goto(url,{waitUntil:'networkidle',timeout:60000}); }catch(e){console.log('goto',e.message)}
 await p.waitForTimeout(2000);
 // dismiss cookie banners
 for (const t of ['Accepter','Tout accepter','Accept all cookies','Accept only essential cookies','Refuser','Tout refuser','J\'accepte','Fermer']) { try{ const el=p.getByRole('button',{name:t}).first(); if(await el.isVisible({timeout:300})) {await el.click(); await p.waitForTimeout(600);} }catch(e){} }
 console.log('title:',await p.title());
 const r=await p.evaluate((needle)=>{
   const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
   while(n=w.nextNode()){const i=n.textContent.indexOf(needle); if(i>=0){const rg=document.createRange();rg.setStart(n,i);rg.setEnd(n,i+needle.length);
     const el=n.parentElement; el.scrollIntoView({block:'center'}); window.scrollBy(0,-innerHeight*0.1);
     const b=rg.getBoundingClientRect(); return {x:b.x,y:b.y,w:b.width,h:b.height};}}
   return null;},needle);
 await p.waitForTimeout(800);
 const r2=await p.evaluate((needle)=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
   while(n=w.nextNode()){const i=n.textContent.indexOf(needle); if(i>=0){const rg=document.createRange();rg.setStart(n,i);rg.setEnd(n,i+needle.length);const rs=[...rg.getClientRects()].map(b=>({x:b.x,y:b.y,w:b.width,h:b.height}));return rs;}} return null;},needle);
 console.log('bbox:',JSON.stringify(r2));
 await p.screenshot({path:out,type:'jpeg',quality:88}); await b.close();
})();
