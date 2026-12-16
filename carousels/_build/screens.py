# Generic French UI screens (no third-party branding)
FONTS='/tmp/claude-0/s/098873126789/scratchpad/fonts/fonts.css'
BASE=f'''<link rel="stylesheet" href="file://{FONTS}"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:Inter,sans-serif;color:#1a1a1a;-webkit-font-smoothing:antialiased}}
.status{{height:54px;display:flex;justify-content:space-between;align-items:center;padding:14px 30px 0 34px;font-weight:600;font-size:16px}}
.sicons{{display:flex;gap:6px;align-items:center}}
.bar{{width:3px;background:#1a1a1a;border-radius:1px;display:inline-block;margin-left:1.5px}}
.batt{{width:25px;height:12px;border:1.5px solid #1a1a1a;border-radius:3.5px;padding:1.5px;opacity:.9}}.batt i{{display:block;height:100%;width:75%;background:#1a1a1a;border-radius:1.5px}}
</style>'''
def status(dark=False):
    return '''<div class="status"><span>9:41</span><span class="sicons"><span><i class="bar" style="height:5px"></i><i class="bar" style="height:7px"></i><i class="bar" style="height:9px"></i><i class="bar" style="height:11px"></i></span>
<svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5l2.4-2.9a3.6 3.6 0 0 0-4.8 0zM3.6 6.4a6.6 6.6 0 0 1 8.8 0l1.5-1.8a9 9 0 0 0-11.8 0zM.6 2.9a11.5 11.5 0 0 1 14.8 0" fill="#1a1a1a" stroke="none"/></svg><span class="batt"><i></i></span></span></div>'''

def chat_phone(msgs,title='Assistant IA',typing=False,input_text='Écrivez votre message…'):
    """msgs: list of (role,text) role in 'u','a'"""
    b=''
    for r,t in msgs:
        if r=='u': b+=f'<div class="m u">{t}</div>'
        elif r=='a': b+=f'<div class="row"><div class="av"></div><div class="m a">{t}</div></div>'
        elif r=='day': b+=f'<div class="day">{t}</div>'
    if typing: b+='<div class="row"><div class="av"></div><div class="m a typ"><i></i><i></i><i></i></div></div>'
    return BASE+f'''<style>
body{{background:#fbf9f6;display:flex;flex-direction:column}}
.hd{{display:flex;align-items:center;gap:12px;padding:10px 22px 14px;border-bottom:1px solid #ece6de}}
.hd .back{{font-size:30px;color:#393e48;line-height:1;margin-right:4px}}
.hd .lg{{width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f2d6c6,#e1a88b);display:flex;align-items:center;justify-content:center}}
.hd b{{font-size:17px;font-weight:600}} .hd small{{display:block;font-size:12.5px;color:#8a857e;font-weight:400}}
.list{{flex:1;padding:18px 18px;display:flex;flex-direction:column;gap:14px;justify-content:flex-start}}
.m{{max-width:78%;padding:13px 16px;border-radius:20px;font-size:17px;line-height:1.38}}
.u{{align-self:flex-end;background:#393e48;color:#fff;border-bottom-right-radius:6px}}
.row{{display:flex;gap:8px;align-items:flex-end}}
.av{{width:26px;height:26px;border-radius:50%;flex:none;background:radial-gradient(circle at 35% 30%,#f2d6c6,#e1a88b)}}
.a{{background:#efe9e2;color:#1a1a1a;border-bottom-left-radius:6px}}
.day{{align-self:center;font-size:12.5px;color:#9b958d;letter-spacing:.04em}}
.typ{{display:flex;gap:5px;padding:16px 18px}}.typ i{{width:8px;height:8px;border-radius:50%;background:#a59f97;display:block}}.typ i:nth-child(2){{opacity:.7}}.typ i:nth-child(3){{opacity:.45}}
.in{{margin:10px 16px 34px;display:flex;gap:10px;align-items:center}}
.in .f{{flex:1;border:1px solid #e3ddd5;background:#fff;border-radius:24px;padding:13px 18px;font-size:16px;color:#a49e96}}
.in .s{{width:44px;height:44px;border-radius:50%;background:#e1a88b;display:flex;align-items:center;justify-content:center;color:#fff;font-size:20px;font-weight:700}}
.home{{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:134px;height:5px;border-radius:3px;background:#1a1a1a}}
</style>{status()}<div class="hd"><span class="back">‹</span><div class="lg"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M12 2l2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2z" fill="#fff"/></svg></div><div><b>{title}</b><small>en ligne</small></div></div>
<div class="list">{b}</div><div class="in"><div class="f">{input_text}</div><div class="s">↑</div></div><div class="home"></div>'''

def safari(url,tabs,body_html,device='desktop'):
    tabs_html=''.join(f'<div class="tab{" on" if i==0 else ""}">{t}</div>' for i,t in enumerate(tabs))
    return BASE+f'''<style>
body{{background:#fff;display:flex;flex-direction:column}}
.chrome{{background:#f3efe9;border-bottom:1px solid #e2dcd3;padding:14px 18px 0}}
.top{{display:flex;align-items:center;gap:14px}}
.dots{{display:flex;gap:8px}}.dots i{{width:13px;height:13px;border-radius:50%;display:block;background:#e0c9bb}}.dots i:nth-child(2){{background:#e9d9cc}}.dots i:nth-child(3){{background:#d9cfc4}}
.nav{{color:#8b857d;font-size:22px;letter-spacing:10px}}
.url{{flex:1;margin:0 60px;background:#fff;border-radius:10px;padding:9px 16px;font-size:15px;color:#393e48;text-align:center;border:1px solid #e5dfd7}}
.url span{{color:#a09a92}}
.tabs{{display:flex;gap:2px;margin-top:12px}}
.tab{{padding:9px 18px;font-size:13.5px;color:#7d776f;border-radius:9px 9px 0 0;max-width:260px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.tab.on{{background:#fff;color:#1a1a1a;font-weight:500}}
.page{{flex:1;overflow:hidden}}
</style><div class="chrome"><div class="top"><div class="dots"><i></i><i></i><i></i></div><div class="nav">‹ ›</div><div class="url">🔒︎ {url}</div></div><div class="tabs">{tabs_html}</div></div><div class="page">{body_html}</div>'''

def page_css():
    return '''<style>.art{padding:48px 90px;font-family:Inter}
.kick{font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:#c98d70;font-weight:600}
.art h1{font-family:Archivo;font-stretch:80%;font-weight:800;font-size:46px;line-height:1.05;margin:14px 0 16px;text-transform:uppercase;letter-spacing:-.01em}
.art p{font-size:18px;line-height:1.6;color:#393e48;margin-bottom:14px;max-width:760px}
.ph{height:12px;border-radius:6px;background:#ece6de;margin:12px 0}
</style>'''

def calendar_mac(title,events):
    """events: list of (col,row_start,row_len,label,color)"""
    days=['Lun','Mar','Mer','Jeu','Ven','Sam','Dim']
    grid=''
    for c,r,l,lab,col in events:
        grid+=f'<div class="ev" style="grid-column:{c+2};grid-row:{r+2}/span {l};background:{col}">{lab}</div>'
    hours=''.join(f'<div class="hr" style="grid-row:{i+2}">{h}</div>' for i,h in enumerate(['9 h','10 h','11 h','12 h','13 h','14 h','15 h','16 h','17 h']))
    head=''.join(f'<div class="dh" style="grid-column:{i+2}">{d}</div>' for i,d in enumerate(days))
    lines=''.join(f'<div class="ln" style="grid-row:{i+2}"></div>' for i in range(9))
    return BASE+f'''<style>body{{background:#fff;display:flex}}
.side{{width:250px;background:#f6f2ec;border-right:1px solid #e7e1d9;padding:30px 24px}}
.side h3{{font-size:13px;letter-spacing:.18em;color:#8d877f;text-transform:uppercase;margin:22px 0 12px}}
.side .it{{display:flex;align-items:center;gap:10px;font-size:15px;margin:10px 0;color:#393e48}}.side .it i{{width:12px;height:12px;border-radius:3px;display:block}}
.main{{flex:1;padding:26px 30px}}
.ttl{{font-family:Archivo;font-stretch:80%;font-weight:800;font-size:34px;text-transform:uppercase;margin-bottom:18px}}
.g{{display:grid;grid-template-columns:60px repeat(7,1fr);grid-template-rows:40px repeat(9,1fr);height:calc(100% - 70px);position:relative}}
.dh{{grid-row:1;font-size:14px;color:#6d675f;font-weight:600;text-align:left;padding-left:8px}}
.hr{{grid-column:1;font-size:12px;color:#a09a92}}
.ln{{grid-column:2/9;border-top:1px solid #efeae3}}
.ev{{margin:3px 4px;border-radius:8px;padding:8px 10px;font-size:17px;font-weight:600;color:#1a1a1a;line-height:1.25;z-index:2}}
</style><div class="side"><h3>Agenda</h3><div class="it"><i style="background:#e1a88b"></i>Société</div><div class="it"><i style="background:#cfc6bb"></i>Comptabilité</div><div class="it"><i style="background:#393e48"></i>Déclarations</div></div>
<div class="main"><div class="ttl">{title}</div><div class="g">{head}{hours}{lines}{grid}</div></div>'''

def notes_ipad(title,items,checked=()):
    li=''.join(f'<div class="li"><span class="ck{" on" if i in checked else ""}">{"✓" if i in checked else ""}</span><span>{t}</span></div>' for i,t in enumerate(items))
    return BASE+f'''<style>body{{background:#fdfbf8}}
.tb{{display:flex;justify-content:space-between;padding:6px 34px 0;color:#c98d70;font-size:17px;font-weight:500}}
.wrap{{padding:30px 56px}}
.date{{font-size:14px;color:#a39d95;text-align:center;margin-bottom:26px}}
h1{{font-family:Archivo;font-stretch:80%;font-weight:800;font-size:44px;text-transform:uppercase;letter-spacing:-.01em;margin-bottom:28px}}
.li{{display:flex;gap:18px;align-items:center;font-size:23px;padding:16px 0;border-bottom:1px solid #f0ebe4;color:#1a1a1a}}
.ck{{width:30px;height:30px;border-radius:50%;border:2px solid #d8cfc5;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font-size:17px;font-weight:700}}
.ck.on{{background:#e1a88b;border-color:#e1a88b}}
</style>{status()}<div class="tb"><span>‹ Notes</span><span>Terminé</span></div><div class="wrap"><div class="date">Mis à jour aujourd’hui</div><h1>{title}</h1>{li}</div>'''

def booking_phone():
    return BASE+'''<style>body{background:linear-gradient(180deg,#f2ede3,#f7f3ec)}
.w{padding:20px 26px}
.br{font-size:12.5px;letter-spacing:.24em;color:#c98d70;font-weight:600;text-transform:uppercase;margin-top:12px}
h1{font-family:Archivo;font-stretch:78%;font-weight:800;font-size:44px;line-height:.98;text-transform:uppercase;margin:12px 0 10px;letter-spacing:-.01em}
p{font-size:16px;color:#393e48;line-height:1.5}
.cal{margin-top:24px;background:#fff;border-radius:22px;padding:20px 18px;box-shadow:0 8px 24px rgba(57,62,72,.06)}
.mo{font-weight:600;font-size:16px;margin-bottom:14px;display:flex;justify-content:space-between}
.days{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;text-align:center;font-size:14px;color:#393e48}
.days .h{color:#a39d95;font-size:12px}
.days .on{background:#393e48;color:#fff;border-radius:50%;}
.days span{padding:8px 0}
.sl{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
.sl div{border:1.5px solid #e1a88b;border-radius:14px;padding:13px;text-align:center;font-size:16px;font-weight:600;color:#1a1a1a}
.sl .sel{background:#e1a88b;color:#fff}
.cta{margin-top:22px;background:#1a1a1a;color:#fff;border-radius:16px;padding:17px;text-align:center;font-weight:600;font-size:17px;letter-spacing:.02em}
</style>'''+status()+'''<div class="w"><div class="br">Madame Caci</div><h1>Appel<br>diagnostic</h1><p>On part de votre situation réelle : activité, lieu de vie, projets.</p>
<div class="cal"><div class="mo"><span>Janvier</span><span style="color:#c98d70">‹ ›</span></div><div class="days">
<span class="h">L</span><span class="h">M</span><span class="h">M</span><span class="h">J</span><span class="h">V</span><span class="h">S</span><span class="h">D</span>
<span>5</span><span>6</span><span class="on">7</span><span>8</span><span>9</span><span style="color:#c9c2b9">10</span><span style="color:#c9c2b9">11</span>
<span>12</span><span>13</span><span>14</span><span>15</span><span>16</span><span style="color:#c9c2b9">17</span><span style="color:#c9c2b9">18</span></div>
<div class="sl"><div>10:00</div><div class="sel">11:30</div><div>14:00</div><div>16:30</div></div></div>
<div class="cta">Réserver mon appel</div></div>'''

def reminders_phone(title,items,sub=''):
    li=''.join(f'<div class="li"><span class="ck"></span><div><b>{t}</b><small>{s}</small></div></div>' for t,s in items)
    return BASE+f'''<style>body{{background:#fdfbf8}}
.w{{padding:8px 24px}}
.tb{{color:#c98d70;font-size:17px;font-weight:500;padding:6px 0 16px}}
h1{{font-family:Archivo;font-stretch:80%;font-weight:800;font-size:38px;text-transform:uppercase;line-height:1;color:#c98d70;margin-bottom:6px}}
.sub{{font-size:14px;color:#9b958d;margin-bottom:16px}}
.li{{display:flex;gap:14px;align-items:flex-start;padding:15px 0;border-bottom:1px solid #f0ebe4}}
.ck{{width:24px;height:24px;border-radius:50%;border:2px solid #d8cfc5;flex:none;margin-top:2px}}
.li b{{display:block;font-weight:500;font-size:17.5px;line-height:1.3}}.li small{{font-size:14px;color:#9b958d}}
</style>{status()}<div class="w"><div class="tb">‹ Listes</div><h1>{title}</h1><div class="sub">{sub}</div>{li}</div>'''

def timeline_page(h,kick,rows):
    r=''.join(f'<div class="r"><div class="yr">{a}</div><div class="bx">{"".join(f"<span>{x}</span>" for x in b)}</div></div>' for a,b in rows)
    return f'''<style>.tl{{padding:44px 70px;font-family:Inter}}
.kick{{font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:#c98d70;font-weight:600}}
.tl h1{{font-family:Archivo;font-stretch:78%;font-weight:800;font-size:50px;line-height:1;margin:12px 0 30px;text-transform:uppercase}}
.r{{display:flex;gap:26px;align-items:center;padding:18px 0;border-top:1px solid #eee8e0}}
.yr{{width:150px;font-weight:700;font-size:20px;color:#393e48}}
.bx{{display:flex;gap:12px;flex-wrap:wrap}}.bx span{{background:#f4ede6;border-radius:30px;padding:10px 18px;font-size:17px;color:#1a1a1a}}
.bx span:first-child{{background:#e1a88b;color:#fff}}
</style><div class="tl"><div class="kick">{kick}</div><h1>{h}</h1>{r}</div>'''
