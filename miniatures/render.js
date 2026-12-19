// Générateur de miniatures — compte Instagram "Tiziana Caci — entrepreneure"
// Usage : node render.js sujets.json   → PNG 1080x1350 (4:5) dans out/
// Chaque entrée : { id, type, ...champs }  — types :
//   citation  : { texte, fond: "sombre"|"beige"|"taupe"|"blanc", signature?:true, page?:"1 / 6" }
//   chiffre   : { chiffre:"800+", legende:"ENTREPRENEURS…", fond? }
//   photo     : { photo:"photos/x.jpg", titre?, position?: "haut"|"bas", voile?:true }
//   couverture: { photo, titre, sousTitre?, fond? }  (photo en haut, bandeau texte en bas — couverture reel/carrousel)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

const C = { sombre: '#2a241f', beige: '#e7e1d8', taupe: '#cfc6b9', blanc: '#fcfaf8' };
const ink = f => (f === 'sombre' ? '#f3eee8' : '#2a241f');
const font = 'data:font/woff2;base64,' + fs.readFileSync(path.resolve(__dirname, 'fonts/Jost-latin.woff2')).toString('base64');
const img = p => 'data:image/jpeg;base64,' + fs.readFileSync(path.resolve(__dirname, p)).toString('base64');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\n/g, '<br>');

const base = `
@font-face{font-family:Jost;src:url(${font}) format('woff2');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Jost;overflow:hidden}
.c{width:100%;height:100%;position:relative;display:flex;align-items:center;justify-content:center;text-align:center}
.cap{text-transform:uppercase;letter-spacing:.2em}
.sig{position:absolute;left:0;right:0;font-size:24px;font-weight:500;letter-spacing:.22em}
.q{font-size:40px;font-weight:500;line-height:1.75;letter-spacing:.2em;max-width:820px}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}`;

function body(s) {
  const f = s.fond || 'beige', bg = C[f], col = ink(f);
  if (s.type === 'citation') return `<div class="c" style="background:${bg};color:${col}">
    ${s.signatureHaut ? `<div class="sig cap" style="top:72px">Tiziana Caci</div>` : ''}
    <div class="q cap">${esc(s.texte)}</div>
    ${s.page ? `<div class="sig" style="bottom:72px">${esc(s.page)}</div>` : ''}
    ${s.signature !== false && !s.page ? `<div class="sig cap" style="bottom:72px">Tiziana Caci</div>` : ''}</div>`;
  if (s.type === 'chiffre') return `<div class="c" style="background:${C[s.fond || 'blanc']};color:${ink(s.fond || 'blanc')};flex-direction:column">
    <div style="font-size:190px;font-weight:300;line-height:1">${esc(s.chiffre)}</div>
    <div class="cap" style="font-size:26px;font-weight:500;letter-spacing:.18em;line-height:1.8;margin-top:34px">${esc(s.legende)}</div></div>`;
  if (s.type === 'photo') {
    const bas = s.position !== 'haut';
    return `<div class="c"><div class="ph" style="background-image:url(${img(s.photo)})"></div>
    ${s.titre ? `<div style="position:absolute;inset:0;background:linear-gradient(${bas ? '180deg' : '0deg'},rgba(42,36,31,0) 45%,rgba(42,36,31,.72))"></div>
    <div class="q cap" style="position:absolute;${bas ? 'bottom' : 'top'}:120px;color:#f3eee8">${esc(s.titre)}</div>` : ''}
    <div class="sig cap" style="${bas ? 'top' : 'bottom'}:64px;color:#f3eee8;text-shadow:0 1px 8px rgba(0,0,0,.25)">Tiziana Caci</div></div>`;
  }
  if (s.type === 'couverture') return `<div class="c" style="flex-direction:column;background:${bg};color:${col}">
    <div style="position:relative;width:100%;height:860px"><div class="ph" style="background-image:url(${img(s.photo)})"></div></div>
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 90px">
      <div class="q cap" style="font-size:38px">${esc(s.titre)}</div>
      ${s.sousTitre ? `<div class="cap" style="font-size:22px;font-weight:400;letter-spacing:.22em;margin-top:22px;opacity:.75">${esc(s.sousTitre)}</div>` : ''}
    </div></div>`;
  throw new Error('type inconnu: ' + s.type);
}

(async () => {
  const list = JSON.parse(fs.readFileSync(process.argv[2] || 'sujets.json', 'utf8'));
  const out = path.resolve(__dirname, 'out'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const s of list) {
    await p.setContent(`<html><head><style>${base}</style></head><body>${body(s)}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, s.id + '.png') });
    console.log('ok', s.id);
  }
  await b.close();
})();
