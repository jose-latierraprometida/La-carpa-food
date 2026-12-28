import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent/'tarjeta-regalo'
def svg(name,h,fill):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block;flex:none" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
W='#460e20';C='#f4ece4'
TICKS='<svg class="tk" viewBox="0 0 22 12"><path d="M1 6l4 4 8-9M8 10l1 1 8-10" fill="none" stroke="#c0485a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def head():
    return f"""<div class="bar"><span class="back">‹</span><div class="av">{svg("isotipo",44,C)}</div>
<div class="who"><b>A Solaz 🍷</b><small>en línea</small></div></div>"""
def msg(side,text,time):
    t=TICKS if side=='me' else ''
    return f'<div class="m {side}"><p>{text}</p><span class="t">{time}{t}</span></div>'
SEND='<i><svg viewBox="0 0 24 24"><path d="M3 20l18-8L3 4v6l12 2-12 2z" fill="#f4ece4"/></svg></i>'
def foot(label):
    return f'<div class="input"><span>Escribe un mensaje</span>{SEND}</div><div class="lab">{label}</div>'
DATA=[
 ('Primera cita',['Amiga, me comí una bandeja paisa antes de la primera cita 😭','Y la noche pintaba bien…'],
  ['Pásala por inocente 😇','Si la noche pinta bien, pide algo liviano. Frijoles, chicharrón y pasión no combinan 🫠','Y chicle en la cartera 😉']),
 ('Primera cita',['Llegué sin condón porque «no iba a pasar nada»…','…y pasó 🙈'],
  ['Pásala por inocente 😇','Siempre en la cartera, por si acaso.','Mejor tenerlo y no usarlo que quedarse con las ganas 😏']),
 ('Primera cita',['Le conté toda mi vida en la primera cita. Toda. Hasta lo de mi ex 🫣'],
  ['Pásala por inocente 😇','Deja algo para la segunda.','El misterio también es juego previo 😏']),
 ('Los tragos',['Me tomé unos tragos de más para soltarme…','y me quedé dormida 😴'],
  ['Pásala por inocente 😇','Uno te suelta, tres te apagan.','Brinda, pero llega despierta a la mejor parte de la noche 🥂']),
 ('En pareja',['¿Por qué no adivina lo que me gusta? 😤'],
  ['Pásala por inocente 😇','Nadie lee mentes.','Guía su mano o dile «así sí» 😉']),
 ('En pareja',['Siempre lo dejamos para las 11 p. m. y ya no damos más 🥱'],
  ['Pásala por inocente 😇','Agendar no mata la pasión.','Lo que la mata es el cansancio.']),
 ('En pareja',['Confieso: a veces finjo para que termine rápido 🤫'],
  ['Pásala por inocente 😇','Así nunca aprende lo que sí te gusta.','Un «despacio» a tiempo vale más.']),
 ('El ambiente',['Prendimos la luz del techo y se acabó el misterio 💡😩'],
  ['Pásala por inocente 😇','Apágala. Una lámpara o una vela cambia todo…','…y si es vela de masaje, mejor 😉']),
]
slides=[]
slides.append(f"""<section class="slide">{head()}
<div class="chat"><div class="day">Hoy · 28 de diciembre</div>
{msg('me','Amiga… ¿te cuento las inocentadas que he hecho en la cama? 🙈','11:45 p. m.')}
{msg('her','Cuéntamelo todo 😏','11:45 p. m.')}
<div class="card"><h1>Inocentadas<br>en la cama</h1><p>y tips para que no te pasen 😇</p></div>
<div class="typing"><span></span><span></span><span></span></div>
</div><div class="lab swipe">Desliza →</div></section>""")
FR=['¡Inocentada! 😇','Ay, amiga… ¡inocentada! 🙈','¡Clásica inocentada! 😅']
for i,(cat,mine,hers) in enumerate(DATA,1):
    hers=[FR[(i-1)%3] if x=='Pásala por inocente 😇' else x for x in hers]
    m=45+i; t1=f'11:{m:02d} p. m.'; t2=f'11:{m+1:02d} p. m.'
    body=''.join(msg('me',x,t1) for x in mine)+''.join(msg('her',x,t2) for x in hers)
    slides.append(f"""<section class="slide">{head()}<div class="chat"><div class="day">Hoy</div>{body}</div>{foot(f'Inocentada #{i} · {cat}')}</section>""")
slides.append(f"""<section class="slide">{head()}
<div class="chat"><div class="day">Hoy</div>
{msg('me','Ya me las sé todas 😌','11:58 p. m.')}
<div class="card"><h1>Ahora sí,<br>nadie te la<br>vuelve a pasar</h1><p>Nadie nace aprendida.</p></div>
{msg('her','¿Cuál te pasó a ti? Cuéntanos 👇','11:59 p. m.')}
{msg('her','Encuentra tu receta en <b>asolaz.com</b> 🍷','11:59 p. m.')}
</div>{foot('Link en la bio · asolaz.com')}</section>""")
css=f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#777;font-family:Archivo,"Noto Color Emoji",Arial,sans-serif}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:0 0 40px;background:#efe5dc}}
.slide::before{{content:"";position:absolute;inset:0;background:url(patron-vino.png) center/300px auto repeat;opacity:.06}}
.bar{{position:relative;height:150px;background:{W};display:flex;align-items:center;gap:22px;padding:0 48px;color:{C}}}
.back{{font-size:64px;line-height:1;margin-top:-8px;opacity:.85}}
.av{{width:84px;height:84px;border-radius:50%;background:#6a1a30;display:grid;place-items:center}}
.who b{{display:block;font-size:34px;font-weight:700}}
.who small{{font-size:22px;opacity:.75}}
.chat{{position:relative;padding:36px 56px;display:flex;flex-direction:column;gap:18px}}
.day{{align-self:center;background:rgba(70,14,32,.1);color:#5a3a40;font-size:20px;padding:8px 20px;border-radius:12px;margin-bottom:10px}}
.m{{max-width:760px;padding:22px 28px 14px;border-radius:30px;font-size:34px;line-height:1.35;box-shadow:0 2px 0 rgba(0,0,0,.06)}}
.m p{{margin-bottom:6px}}
.her{{align-self:flex-start;background:{W};color:{C};border-top-left-radius:8px}}
.me{{align-self:flex-end;background:#fffaf5;color:#2b1418;border-top-right-radius:8px}}
.t{{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:18px;opacity:.6}}
.tk{{width:24px;height:14px}}
.card{{align-self:center;margin:44px 0 20px;text-align:center;color:{W}}}
.card h1{{font-stretch:125%;font-weight:900;text-transform:uppercase;font-size:92px;line-height:.98}}
.card p{{margin-top:22px;font-size:40px;font-style:italic;color:#c0485a}}
.typing{{align-self:flex-start;background:#fffaf5;border-radius:30px;border-top-left-radius:8px;padding:26px 30px;display:flex;gap:10px}}
.typing span{{width:14px;height:14px;border-radius:50%;background:#b9a3a6}}
.input{{position:absolute;left:48px;right:48px;bottom:120px;height:92px;border-radius:46px;background:#fffaf5;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 36px;font-size:28px;color:#9a8588}}
.input i{{width:68px;height:68px;border-radius:50%;background:{W};display:grid;place-items:center}}.input i svg{{width:34px;height:34px;margin-left:4px}}.m b{{font-weight:700}}
.lab{{position:absolute;left:0;right:0;bottom:48px;text-align:center;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:#7a5a60}}
'''
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,100..900;1,100..125,100..400&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{"".join(slides)}</body></html>'''
(here/'carrusel.html').write_text(html); print('ok')
