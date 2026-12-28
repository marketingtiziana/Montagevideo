"""Cartes B-roll plein écran 1080x1920 (papier ivoire grainé, encre navy, accents violet) au style du short de référence :
fond papier texturé, objets « découpés » (téléphone à UI sombre, bloc-notes noir à puces qui s'écrivent, icônes au trait),
entrées pop / glissées. Zone réservée : incrustation caméra en haut à droite (y 110–456) et sous-titres (y ≈ 560).
Chaque carte : dict du manifeste, temps des éléments en secondes de SORTIE relatives au début de la carte (calculés par engine)."""
import html as H, re

NAVY, VIOLET, LAV, IVORY = '#0D082E', '#5B4BFF', '#A99FFF', '#F4F3F8'
BRAND = '/home/user/Montagevideo/youtube/v8_pays/assets/brand'

CSS = """
@font-face{font-family:FrauncesI;src:url('file:///root/.fonts/Fraunces-Italic-Medium.ttf')}
@font-face{font-family:FrauncesM;src:url('file:///root/.fonts/Fraunces-Medium.ttf')}
@font-face{font-family:FrauncesS;src:url('file:///root/.fonts/Fraunces-SemiBold.ttf')}
:root{--navy:#0D082E;--violet:#5B4BFF;--lav:#A99FFF;--ivory:#F4F3F8;--red:#E5484D;--green:#2F9E6B;
 --spring:cubic-bezier(.34,1.56,.64,1);--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;-webkit-font-smoothing:antialiased;font-family:Inter,sans-serif;color:var(--navy)}
body{background:#F2F2F2}
.paper{position:absolute;inset:0;background:url('file:///home/user/Montagevideo/youtube/shorts_pays/assets/paper_crumple.png') center/cover}
.grain{position:absolute;inset:0;opacity:.08;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='540' height='540'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .05  0 0 0 0 .03  0 0 0 0 .18  0 0 0 .5 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.fibers{position:absolute;inset:0;opacity:.07;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><filter id='f'><feTurbulence type='turbulence' baseFrequency='.004 .03' numOctaves='2' seed='4'/><feColorMatrix values='0 0 0 0 .1  0 0 0 0 .08  0 0 0 0 .25  0 0 0 .6 0'/></filter><rect width='100%' height='100%' filter='url(%23f)'/></svg>")}
.dark .paper{background:radial-gradient(120% 80% at 50% 40%,#1A1540 0%,#0D082E 70%,#08051E 100%)}
.dark .grain{mix-blend-mode:screen;opacity:.35;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='540' height='540'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .8  0 0 0 0 .78  0 0 0 0 1  0 0 0 .35 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.dots{position:absolute;inset:0;opacity:.10;background-image:radial-gradient(#A99FFF 1.6px,transparent 1.7px);background-size:14px 14px}
.mark{position:absolute;left:64px;top:132px;height:34px;opacity:.85}
.stage{position:absolute;left:0;right:0;top:660px;bottom:150px}
@keyframes pop{0%{opacity:0;transform:scale(.6)}60%{opacity:1;transform:scale(1.06)}100%{opacity:1;transform:scale(1)}}
@keyframes up{from{opacity:0;transform:translateY(90px)}to{opacity:1;transform:none}}
@keyframes inL{from{opacity:0;transform:translateX(-140px) rotate(-3deg)}to{opacity:1;transform:none}}
@keyframes inR{from{opacity:0;transform:translateX(140px) rotate(3deg)}to{opacity:1;transform:none}}
@keyframes ch{from{opacity:0}to{opacity:1}}
@keyframes strike{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes blink{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes stamp{0%{opacity:0;transform:rotate(-12deg) scale(2.2)}70%{opacity:1;transform:rotate(-12deg) scale(.94)}100%{opacity:1;transform:rotate(-12deg) scale(1)}}
@keyframes drift{from{transform:translateY(0) rotate(var(--r,0deg))}to{transform:translateY(-26px) rotate(var(--r,0deg))}}
.em{font-family:FrauncesI;font-weight:400;font-style:normal;text-transform:none;letter-spacing:0;color:inherit;padding:0 .1em;margin:0 -.04em;background:linear-gradient(transparent 54%,rgba(169,159,255,.8) 54%,rgba(169,159,255,.8) 90%,transparent 90%) no-repeat 0 0/100% 100%;-webkit-box-decoration-break:clone;box-decoration-break:clone}
@keyframes hl{from{background-size:0% 100%}to{background-size:100% 100%}}
.screen .em,.note .em,.box.dk .em,.col.dk .em{color:#fff;background-image:linear-gradient(transparent 50%,rgba(91,75,255,.95) 50%,rgba(91,75,255,.95) 92%,transparent 92%)}
/* --- téléphone --- */
.phone{position:absolute;left:50%;top:0;width:580px;height:1120px;margin-left:-290px;border-radius:78px;background:#0F0A13;
 box-shadow:0 40px 80px rgba(13,8,46,.35),0 0 0 3px #2A2540 inset;padding:18px}
.screen{position:relative;width:100%;height:100%;border-radius:62px;background:#141120;overflow:hidden;color:#F4F3F8}
.island{position:absolute;left:50%;top:18px;width:140px;height:40px;margin-left:-70px;border-radius:22px;background:#000}
.sbar{position:absolute;top:24px;left:46px;right:40px;display:flex;justify-content:space-between;font:600 22px Inter}
.apphead{position:absolute;top:92px;left:0;right:0;text-align:center;padding-bottom:22px;border-bottom:1px solid rgba(255,255,255,.08)}
.avatar{width:84px;height:84px;border-radius:50%;margin:0 auto 10px;background:linear-gradient(135deg,#5B4BFF,#A99FFF);display:flex;align-items:center;justify-content:center;font:700 34px Inter;color:#fff}
.apphead b{font:600 24px Inter;opacity:.9}
.msgs{position:absolute;top:260px;left:26px;right:26px;display:flex;flex-direction:column;gap:18px}
.bub{max-width:88%;padding:26px 32px;border-radius:36px;font:500 38px/1.3 Inter;transform-origin:left bottom}
.bub.l{align-self:flex-start;background:#2A2638;border-bottom-left-radius:10px}
.bub.r{align-self:flex-end;background:var(--violet);border-bottom-right-radius:10px;transform-origin:right bottom}
.typing{align-self:flex-start;background:#2A2638;border-radius:30px;padding:22px 28px;display:flex;gap:10px}
.typing i{width:14px;height:14px;border-radius:50%;background:#bbb;animation:blink .9s infinite}
.notif{margin:0 22px 18px;padding:24px 26px;border-radius:30px;background:rgba(255,255,255,.12);backdrop-filter:blur(10px);display:flex;gap:20px;align-items:flex-start}
.notif .ic{flex:0 0 64px;height:64px;border-radius:16px;display:flex;align-items:center;justify-content:center}
.notif .tx{flex:1;font:400 28px/1.3 Inter;color:#e8e6f0}
.notif .tx b{display:flex;justify-content:space-between;font:600 28px Inter;color:#fff;margin-bottom:4px}
.notif .tx b span{font:400 21px Inter;opacity:.6}
.lock{position:absolute;top:120px;left:0;right:0;text-align:center}
.lock .time{font:600 150px/1 Inter;letter-spacing:-4px}
.lock .date{font:500 30px Inter;opacity:.8;margin-bottom:6px}
.nstack{position:absolute;top:420px;left:0;right:0}
/* --- bloc-notes noir --- */
.note{position:absolute;left:60px;right:60px;top:40px;border-radius:26px;background:#121018;color:#F4F3F8;padding:80px 64px 70px;
 box-shadow:0 36px 70px rgba(13,8,46,.35);transform:rotate(-1.2deg)}
.note:before{content:"";position:absolute;left:0;right:0;top:0;height:46px;border-radius:26px 26px 0 0;background:repeating-linear-gradient(90deg,#2a2638 0 22px,transparent 22px 44px);opacity:.9}
.note h2{font:600 30px Inter;letter-spacing:.18em;text-transform:uppercase;color:var(--lav);margin:6px 0 34px;display:flex;align-items:center;gap:22px}
.pix{display:grid;grid-template-columns:repeat(8,7px);grid-auto-rows:7px}
.pix i{background:var(--lav)}.pix s{background:transparent}
.li{display:flex;gap:28px;align-items:flex-start;margin:0 0 36px;font:500 58px/1.2 FrauncesM}
.li .b{flex:0 0 54px;height:54px;margin-top:10px;border-radius:12px;display:flex;align-items:center;justify-content:center;font:800 28px Inter}
.li .b.ok{background:#2F9E6B}.li .b.no{background:#E5484D}.li .b.dot{background:var(--violet)}
.li.small{font:400 40px/1.3 Inter;opacity:.8}
.li .t{flex:1}
/* --- contraste / vs --- */
.box{position:absolute;left:70px;right:70px;border-radius:34px;padding:54px 60px;background:#fff;box-shadow:0 26px 60px rgba(13,8,46,.18)}
.box .k{font:700 30px Inter;letter-spacing:.2em;text-transform:uppercase;color:#6B6880;margin-bottom:14px}
.box .h{font:600 88px/1.06 FrauncesS}
.box.dk{background:#121018;color:#F4F3F8}.box.dk .k{color:var(--lav)}
.chip{position:absolute;right:-26px;top:-26px;width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 50px Inter;color:#fff;box-shadow:0 10px 24px rgba(0,0,0,.2)}
.neq{position:absolute;left:0;right:0;text-align:center;font:800 110px Inter;color:var(--violet)}
.vs{position:absolute;left:60px;right:60px;top:40px;display:flex;gap:28px}
.col{flex:1;border-radius:30px;padding:40px 34px;background:#fff;box-shadow:0 26px 60px rgba(13,8,46,.16)}
.col.dk{background:#121018;color:#F4F3F8}
.col .k{font:700 22px Inter;letter-spacing:.16em;text-transform:uppercase;color:#6B6880;margin-bottom:12px}
.col.dk .k{color:var(--lav)}
.col .h{font:600 56px/1.08 FrauncesS;margin-bottom:26px}
.col .r{display:flex;gap:14px;font:500 34px/1.26 Inter;margin-top:18px}
.col .r i{flex:0 0 38px;height:38px;border-radius:10px;display:flex;align-items:center;justify-content:center;font:800 22px Inter;font-style:normal;color:#fff}
.vsb{position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px;border-radius:50%;background:var(--violet);color:#fff;font:800 40px Inter;display:flex;align-items:center;justify-content:center;z-index:3;box-shadow:0 12px 30px rgba(91,75,255,.45)}
/* --- mot fort --- */
.word{position:absolute;left:60px;right:60px;text-align:center}
.word .k{font:700 28px Inter;letter-spacing:.22em;text-transform:uppercase;color:var(--violet);margin-bottom:26px}
.dark .word .k{color:var(--lav)}
.word .big{font:900 118px/1 Inter;letter-spacing:-2px;text-transform:uppercase}
.word .sub{font:500 46px/1.25 FrauncesI;margin-top:34px;padding:0 30px}
.dark .word{color:#F4F3F8}
.ico{display:block;margin:0 auto 40px}
.foot{position:absolute;left:70px;right:70px;font:400 24px/1.35 Inter;color:#6B6880;text-align:center}
.dark .foot{color:#A9A6BF}
.foot b{font-weight:700;color:var(--violet);letter-spacing:.12em;text-transform:uppercase;font-size:20px;margin-right:10px}
/* --- frise --- */
.tl{position:absolute;left:120px;right:80px;top:30px}
.tl:before{content:"";position:absolute;left:22px;top:20px;bottom:20px;width:6px;border-radius:3px;background:var(--navy);opacity:.15}
.ev{position:relative;padding-left:90px;margin-bottom:48px}
.ev:before{content:"";position:absolute;left:8px;top:10px;width:34px;height:34px;border-radius:50%;background:var(--violet);box-shadow:0 0 0 10px rgba(91,75,255,.18)}
.ev .d{font:800 30px Inter;letter-spacing:.1em;text-transform:uppercase;color:var(--violet)}
.ev .x{font:500 44px/1.2 FrauncesM;margin-top:6px}
/* --- titre de liste --- */
.ttl{position:absolute;left:80px;right:80px;top:0;text-align:center;font:600 66px/1.1 FrauncesS}
.dark .ttl{color:#F4F3F8}
/* --- CTA --- */
.cta{position:absolute;left:80px;right:80px;top:640px;text-align:center;color:var(--navy)}
.cta .k{font:700 30px Inter;letter-spacing:.22em;text-transform:uppercase;color:var(--violet)}
.cta .t{font:500 74px/1.12 FrauncesI;margin:40px 0 70px}
.cta .btn{display:inline-flex;align-items:center;gap:20px;padding:30px 54px;border-radius:999px;background:var(--violet);color:#fff;font:800 36px Inter;letter-spacing:.06em;text-transform:uppercase}
.cta img{height:70px;margin-top:120px}
"""


REF_CSS = """
@font-face{font-family:PFI;src:url('file:///root/.fonts/PlayfairI.ttf')}
@font-face{font-family:PFR;src:url('file:///root/.fonts/PlayfairR.ttf')}
:root{--navy:#111111;--violet:#111111;--lav:#FFFFFF;--pop:cubic-bezier(.3,1.5,.5,1)}
body{background:#F3EDE4;color:#1A1919}
.paper{background:url('file:///home/user/Montagevideo/youtube/shorts_pays/assets/paper_ivory.png') center/cover}
.dark .paper{background:url('file:///home/user/Montagevideo/youtube/shorts_pays/assets/paper_anth.png') center/cover}
.grain,.fibers,.dots,.mark{display:none}
@keyframes pop{0%{opacity:0;transform:scale(.9)}60%{opacity:1;transform:scale(1.05)}100%{opacity:1;transform:scale(1)}}
.em{font-family:Inter;font-weight:900;font-style:normal;text-transform:uppercase;letter-spacing:.02em;background:none!important;padding:0;margin:0;color:inherit}
.screen .em,.note .em,.box.dk .em,.col.dk .em{color:#fff}
.phone{background:#0B0B0B;box-shadow:0 40px 80px rgba(0,0,0,.35),0 0 0 3px #2b2b2b inset}
.screen{background:#121212;color:#F2F2F2}
.avatar{background:linear-gradient(135deg,#555,#999)}
.bub.l{background:#2A2A2A}.bub.r{background:#F2F2F2;color:#111}
.typing{background:#2A2A2A}
.note{background:#121212 url('file:///home/user/Montagevideo/youtube/shorts_pays/assets/paper_dark.png') center/cover;color:#F2F2F2;box-shadow:0 36px 70px rgba(0,0,0,.35);transform:rotate(0)}
.note:before{background:repeating-linear-gradient(90deg,#2a2a2a 0 22px,transparent 22px 44px)}
.note h2{color:#F2F2F2}
.pix i{background:#F2F2F2}
.li{font-family:PFR;font-weight:500}
.li .b{border:3px solid #F2F2F2;background:transparent!important;color:#F2F2F2}
.li .b.dot:after{content:"";width:14px;height:14px;border-radius:50%;background:#F2F2F2}
.box{box-shadow:0 26px 60px rgba(0,0,0,.18)}.box .h,.col .h{font-family:PFR}.box .k,.col .k{color:#666}
.box.dk,.col.dk{background:#121212}.box.dk .k,.col.dk .k{color:#BBB}
.chip{background:#111!important;border:4px solid #fff}
.neq{color:#111}.vsb{background:#111;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.col .r i{background:#111!important}.col.dk .r i{background:#F2F2F2!important;color:#111}
.word .k,.foot b,.ev .d{color:#111}.dark .word .k,.dark .foot b{color:#F2F2F2}
.word .sub{font-family:PFI}.ev .x{font-family:PFR}.ttl{font-family:PFR}
.ev:before{background:#111;box-shadow:0 0 0 10px rgba(0,0,0,.08)}.tl:before{background:#111}
.dark .word,.dark .ttl{color:#F2F2F2}.dark .foot{color:#AAA}
"""

ICONS = {   # pictos au trait (viewBox 0 0 120 120), navy
 'doc': '<rect x="26" y="14" width="68" height="92" rx="8"/><path d="M40 38h40M40 54h40M40 70h26"/>',
 'storm': '<path d="M34 62a22 22 0 0 1 4-43 28 28 0 0 1 52 8 18 18 0 0 1-4 35z"/><path d="M62 66l-12 22h16l-10 22"/>',
 'bank': '<path d="M14 46 60 18l46 28z"/><path d="M24 54v38M44 54v38M76 54v38M96 54v38M12 100h96"/>',
 'lock': '<rect x="24" y="52" width="72" height="54" rx="10"/><path d="M38 52V38a22 22 0 0 1 44 0v14"/><circle cx="60" cy="78" r="7"/>',
 'vault': '<rect x="14" y="18" width="92" height="84" rx="10"/><circle cx="60" cy="60" r="24"/><path d="M60 36v10M60 74v10M36 60h10M74 60h10"/><path d="M24 102v8M96 102v8"/>',
 'passport': '<rect x="26" y="12" width="68" height="96" rx="8"/><circle cx="60" cy="52" r="18"/><path d="M42 52h36M60 34c-8 10-8 26 0 36M60 34c8 10 8 26 0 36M44 88h32"/>',
 'globe': '<circle cx="60" cy="60" r="44"/><path d="M16 60h88M60 16c-18 22-18 66 0 88M60 16c18 22 18 66 0 88M24 38h72M24 82h72"/>',
 'scale': '<path d="M60 16v84M36 104h48M22 34h76"/><path d="M22 34 10 64h24zM98 34 86 64h24z"/>',
 'coins': '<ellipse cx="50" cy="36" rx="30" ry="12"/><path d="M20 36v16c0 7 13 12 30 12s30-5 30-12V36"/><path d="M40 70v14c0 7 13 12 30 12s30-5 30-12V60"/><ellipse cx="70" cy="60" rx="30" ry="12"/>',
 'chart': '<path d="M14 14v92h92"/><path d="M26 86l22-26 18 14 30-40"/><path d="M84 34h12v12"/>',
 'search': '<path d="M12 34h34l8 10h52v52H12z"/><circle cx="74" cy="70" r="18"/><path d="M87 83l18 18"/>',
 'plane': '<path d="M10 70l40-8 26-40c4-6 12-4 10 4l-10 34 34-6 6 10-38 14-6 26-10 2-2-24-44 6z"/>',
 'house': '<path d="M16 58 60 20l44 38"/><path d="M28 50v54h64V50"/><path d="M50 104V76h20v28"/>',
 'warn': '<path d="M60 14 108 100H12z"/><path d="M60 46v26M60 84v4"/>',
 'cal': '<rect x="16" y="22" width="88" height="82" rx="10"/><path d="M16 46h88M38 12v20M82 12v20"/><path d="M36 64h12M54 64h12M72 64h12M36 82h12M54 82h12"/>',
 'brief': '<rect x="12" y="38" width="96" height="64" rx="10"/><path d="M42 38V28a8 8 0 0 1 8-8h20a8 8 0 0 1 8 8v10M12 64h96"/>',
 'family': '<circle cx="40" cy="34" r="12"/><circle cx="82" cy="40" r="10"/><path d="M18 100V72a22 22 0 0 1 44 0v28M64 100V76a18 18 0 0 1 36 0v24"/>',
 'walk': '<circle cx="64" cy="18" r="9"/><path d="M60 32 48 64l20 14 6 28M52 50l-14 12M62 38l18 16 16 2M48 64l-10 42"/>',
 'receipt': '<path d="M26 10h68v100l-11-8-11 8-11-8-12 8-11-8-12 8z"/><path d="M40 34h40M40 50h40M40 66h24"/>',
 'person': '<circle cx="60" cy="38" r="20"/><path d="M20 108a40 40 0 0 1 80 0"/>',
 'sun': '<circle cx="60" cy="60" r="22"/><path d="M60 14v14M60 92v14M14 60h14M92 60h14M28 28l10 10M82 82l10 10M92 28 82 38M38 82 28 92"/>',
 'bag': '<path d="M44 30h32l-8-16H52z"/><path d="M44 30C18 52 16 106 60 106s42-54 16-76z"/><path d="M68 58c-4-6-18-6-18 3s18 5 18 15-14 10-19 3M59 50v44"/>',
 'cage': '<path d="M20 30a40 16 0 0 1 80 0v76H20z"/><path d="M36 22v84M52 16v90M68 16v90M84 22v84M20 60h80"/>',
 'flag': '<path d="M26 110V12"/><path d="M26 16c20-10 34 10 54 0s20 0 20 0v40c-20 10-34-10-54 0s-20 0-20 0"/>',
 'clock': '<circle cx="60" cy="60" r="46"/><path d="M60 32v28l18 12"/>',
 'island': '<path d="M10 100q50-22 100 0"/><path d="M58 92c2-24-2-44-10-60"/><path d="M48 32c-10-8-26-6-32 4M48 32c4-12 18-16 28-10M48 32c12-2 24 6 26 16M48 32c-8 2-16 12-14 22"/>',
 'euro': '<circle cx="60" cy="60" r="46"/><path d="M76 40a24 24 0 1 0 0 40M34 54h32M34 66h28"/>',
 'plant': '<path d="M60 108V50"/><path d="M60 70c-26 0-36-18-36-30 18 0 36 10 36 30zM60 56c0-22 14-36 34-36 0 22-14 36-34 36z"/><path d="M36 108h48"/>',
 'sand': '<path d="M30 14h60M30 106h60M36 14c0 30 48 34 48 46S36 76 36 106M84 14c0 30-48 34-48 46s48 16 48 46"/><path d="M48 98c4-10 20-10 24 0z"/>',
}

def icon(name, size=170, color=NAVY, sw=6):
    return (f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 120 120" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

PIX = {'star': ['...##...', '...##...', '.######.', '########', '.######.', '..####..', '.##..##.', '##....##'],
       'alert': ['...##...', '..####..', '..#..#..', '.##..##.', '.##..##.', '##....##', '###..###', '########'],
       'key': ['.###....', '#...#...', '#...####', '#...#.#.', '.###..#.', '........', '........', '........'],
       'heart': ['.##..##.', '########', '########', '########', '.######.', '..####..', '...##...', '........']}

def pix(name):
    return '<div class="pix">' + ''.join('<i></i>' if c == '#' else '<s></s>' for row in PIX[name] for c in row) + '</div>'

def rich(s, t=None):
    s = H.escape(s)
    st = '' if t is None else f' style="animation:hl .38s cubic-bezier(.6,0,.2,1) {max(0, t) + .28:.3f}s both"'
    return re.sub(r'\*(.+?)\*', lambda m: f'<span class="em"{st}>{m.group(1)}</span>', s)

def A(name, t, dur=.45, ease='var(--spring)'):
    return f'animation:{name} {dur}s {ease} {max(0, t):.3f}s both'

def typed(text, t, cps=34):
    """Texte qui s'écrit lettre à lettre (bloc-notes)."""
    out, k = [], 0
    for part in re.split(r'(\*[^*]+\*)', text):
        em = part.startswith('*') and part.endswith('*') and len(part) > 2
        p = part[1:-1] if em else part
        sp = ''.join(f'<span style="{A("ch", t + (k + i) / cps, .01, "linear")}">{H.escape(c)}</span>' for i, c in enumerate(p))
        k += len(p)
        out.append(f'<span class="em" style="animation:hl .3s ease {t + k / cps:.3f}s both">{sp}</span>' if em else sp)
    return ''.join(out), t + k / cps

# ------------------------------------------------------------------ gabarits
def t_phone_chat(c):
    rows = []
    for m in c['msgs']:
        txt, t, side = m[0], m[1], (m[2] if len(m) > 2 else 'l')
        if side == 'l' and t > .5:
            rows.append(f'<div class="typing" style="animation:ch .01s linear {max(0, t - .6):.3f}s both,cardOff .01s linear {t:.3f}s forwards"><i></i><i style="animation-delay:.2s"></i><i style="animation-delay:.4s"></i></div>')
        rows.append(f'<div class="bub {side}" style="{A("pop", t, .42)}">{rich(txt, t)}</div>')
    ini = H.escape(c.get('initial', 'A'))
    return f'''<div class="stage"><div class="phone" style="{A('up', 0, .5, 'var(--ease)')}"><div class="screen">
<div class="island"></div><div class="sbar"><span>9:41</span><span>●●● ▮</span></div>
<div class="apphead"><div class="avatar">{ini}</div><b>{H.escape(c.get('who', 'Abonné'))}</b></div>
<div class="msgs">{''.join(rows)}</div></div></div></div>'''

def t_phone_notifs(c):
    rows = []
    for n in c['notifs']:
        app, title, body, t, tone = n
        col = {'no': '#E5484D', 'ok': '#2F9E6B', 'info': '#5B4BFF'}[tone]
        ic = {'no': '!', 'ok': '✓', 'info': 'i'}[tone]
        rows.append(f'<div class="notif" style="{A("pop", t, .45)}"><div class="ic" style="background:{col};font:800 34px Inter;color:#fff">{ic}</div>'
                    f'<div class="tx"><b>{H.escape(app)}<span>maintenant</span></b><div style="font-weight:600;color:#fff">{rich(title, t)}</div>{rich(body, t)}</div></div>')
    return f'''<div class="stage"><div class="phone" style="{A('up', 0, .5, 'var(--ease)')}"><div class="screen">
<div class="island"></div><div class="sbar"><span></span><span>●●● ▮</span></div>
<div class="lock"><div class="date">{H.escape(c.get('date', 'mardi 14 mars'))}</div><div class="time">{H.escape(c.get('time', '9:41'))}</div></div>
<div class="nstack">{''.join(rows)}</div></div></div></div>'''

def t_note(c):
    items, t_end = [], 0
    for it in c['items']:
        txt, t = it[0], it[1]; kind = it[2] if len(it) > 2 else 'dot'
        body, t_end = typed(txt, t + .18)
        b = {'ok': '✓', 'no': '✕', 'dot': ''}.get(kind, '')
        cls = 'li small' if kind == 'small' else 'li'
        bullet = '' if kind == 'small' else f'<div class="b {kind}" style="{A("pop", t, .35)}">{b}</div>'
        items.append(f'<div class="{cls}">{bullet}<div class="t">{body}</div></div>')
    stamp = ''
    if c.get('stamp'):
        s, t = c['stamp']
        stamp = (f'<div style="position:absolute;right:40px;bottom:-40px;padding:16px 30px;border:6px solid #E5484D;border-radius:14px;'
                 f'color:#E5484D;font:900 44px Inter;letter-spacing:.12em;text-transform:uppercase;background:rgba(18,16,24,.9);{A("stamp", t, .4)}">{H.escape(s)}</div>')
    return f'''<div class="stage"><div class="note" style="{A('up', 0, .5, 'var(--ease)')}">
<h2>{pix(c.get('pix', 'star'))}{H.escape(c['title'])}</h2>{''.join(items)}{stamp}</div>{foot(c, 1020)}</div>'''

def t_contrast(c):
    (k1, h1, t1, ok1), (k2, h2, t2, ok2) = c['a'], c['b']
    chip = lambda ok, t: (f'<div class="chip" style="background:{"#2F9E6B" if ok else "#E5484D"};{A("pop", t + .25, .4)}">{"✓" if ok else "✕"}</div>')
    return f'''<div class="stage">
<div class="box" style="top:30px;{A('inL', t1, .5, 'var(--ease)')}"><div class="k">{H.escape(k1)}</div><div class="h">{rich(h1, t1)}</div>{chip(ok1, t1)}</div>
<div class="neq" style="top:420px;{A('pop', t2 - .15, .4)}">≠</div>
<div class="box dk" style="top:600px;{A('inR', t2, .5, 'var(--ease)')}"><div class="k">{H.escape(k2)}</div><div class="h">{rich(h2, t2)}</div>{chip(ok2, t2)}</div>
{foot(c, 940)}</div>'''

def t_word(c):
    ic = icon(c['icon'], 200, NAVY) if c.get('icon') else ''
    sub = f'<div class="sub" style="{A("up", c["t_sub"], .5, "var(--ease)")}">{rich(c["sub"], c["t_sub"])}</div>' if c.get('sub') else ''
    t = c.get('t', 0)
    return f'''<div class="stage"><div class="word" style="top:{c.get('y', 60)}px">
<div style="{A('pop', t, .45)}">{ic}</div><div class="k" style="{A('up', t + .1, .45, 'var(--ease)')}">{rich(c.get('kicker', ''), t)}</div>
<div class="big" style="font-size:{c.get('size', 118)}px;{A('pop', t + .15, .5)}">{rich(c['big'], t + .15)}</div>{sub}</div>{foot(c, 1000)}</div>'''

def t_vs(c):
    def col(d, side, dk):
        rows = ''.join(f'<div class="r" style="{A("up", t, .4, "var(--ease)")}"><i style="background:{"#2F9E6B" if k == "ok" else "#E5484D"}">{"✓" if k == "ok" else "✕"}</i><span>{rich(x, t)}</span></div>'
                       for x, t, k in d['rows'])
        return (f'<div class="col{" dk" if dk else ""}" style="{A("inL" if side == "l" else "inR", d["t"], .5, "var(--ease)")}">'
                f'<div class="k">{H.escape(d["k"])}</div><div class="h">{rich(d["h"], d["t"])}</div>{rows}</div>')
    tv = min(c['l']['t'], c['r']['t']) + .2
    title = f'<div class="ttl" style="{A("up", 0, .45, "var(--ease)")}">{rich(c["title"], .1)}</div>' if c.get('title') else ''
    top = 190 if c.get('title') else 40
    return f'''<div class="stage">{title}<div class="vs" style="top:{top}px">{col(c['l'], 'l', False)}{col(c['r'], 'r', True)}
<div class="vsb" style="{A('pop', tv, .4)}">VS</div></div>{foot(c, 1010)}</div>'''

def t_timeline(c):
    evs = ''.join(f'<div class="ev" style="{A("inL", t, .45, "var(--ease)")}"><div class="d">{H.escape(d)}</div><div class="x">{rich(x, t)}</div></div>'
                  for d, x, t in c['events'])
    title = f'<div class="ttl" style="{A("up", 0, .45, "var(--ease)")}">{rich(c["title"], .1)}</div>'
    return f'<div class="stage">{title}<div class="tl" style="top:200px">{evs}</div>{foot(c, 1010)}</div>'

def t_cta(c):
    return f'''<div class="cta"><div class="k" style="{A('up', .05, .45, 'var(--ease)')}">La vidéo complète</div>
<div class="t" style="{A('up', .2, .5, 'var(--ease)')}">{rich(c['title'], .6)}</div>
<div class="btn" style="{A('pop', .55, .45)}">Sur la chaîne ▸</div></div>'''

def foot(c, y):
    if not c.get('note'): return ''
    tag, txt, t = c['note']
    return f'<div class="foot" style="top:{y}px;{A("ch", t, .4, "linear")}"><b>{H.escape(tag)}</b>{rich(txt)}</div>'

def t_search(c):
    q, tq = typed(c['query'], c['t_q'], 22)
    res = ''.join(f'<div style="margin:0 26px 26px;{A("up", t, .4, "var(--ease)")}"><div style="height:250px;border-radius:24px;background:linear-gradient(135deg,#3a3550,#24202f);display:flex;align-items:center;justify-content:center">'
                  f'<div style="width:86px;height:60px;border-radius:16px;background:#E5484D;display:flex;align-items:center;justify-content:center;font:900 30px Inter;color:#fff">▶</div></div>'
                  f'<div style="font:600 27px/1.3 Inter;margin-top:12px">{H.escape(x)}</div></div>' for x, t in c['results'])
    return f'''<div class="stage"><div class="phone" style="{A('up', 0, .5, 'var(--ease)')}"><div class="screen">
<div class="island"></div><div class="sbar"><span>9:41</span><span>●●● ▮</span></div>
<div style="position:absolute;top:100px;left:26px;right:26px;height:76px;border-radius:38px;background:#2A2638;display:flex;align-items:center;padding:0 30px;gap:16px;font:500 30px Inter">
<span style="opacity:.6">⌕</span><span>{q}</span></div>
<div style="position:absolute;top:210px;left:0;right:0">{res}</div></div></div></div>'''

def t_sketch(c):
    import sketch
    return sketch.scene(c)

TPL = {'sketch': t_sketch, 'search': t_search, 'chat': t_phone_chat, 'notifs': t_phone_notifs, 'note': t_note, 'contrast': t_contrast, 'word': t_word,
       'vs': t_vs, 'timeline': t_timeline, 'cta': t_cta}

def page(c):
    dark, mark, deco = bool(c.get('dark')), '', '<style>' + REF_CSS + '</style>'
    if c['tpl'] == 'sketch':
        import sketch; deco += '<style>' + sketch.CSS + '</style>'
    if c.get('bg'):                       # carte posée sur un B-roll : fond transparent, le plan vidéo est composé dessous
        deco += '<style>body{background:transparent!important}.paper,.grain,.deco .blob,.deco .dots{display:none!important}</style>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@keyframes cardOff{{to{{opacity:0;height:0;padding:0;margin:0}}}}</style></head>'
            f'<body class="{"dark" if dark else ""}"><div class="paper"></div>{deco}<div class="grain"></div>{mark}{TPL[c["tpl"]](c)}</body></html>')
