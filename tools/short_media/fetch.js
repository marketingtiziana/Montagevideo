const {chromium}=require('playwright');
const urls=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1600},locale:'fr-FR'});
for(const [i,u] of urls.entries()){try{const r=await p.goto(u,{waitUntil:'domcontentloaded',timeout:45000});await p.waitForTimeout(2500);
const t=await p.evaluate(()=>document.body.innerText);require('fs').writeFileSync(`src/p${i}.txt`,u+'\n'+t);console.log(i,r.status(),await p.title(),t.length);}catch(e){console.log(i,'ERR',e.message.slice(0,100))}}
await b.close();})();
