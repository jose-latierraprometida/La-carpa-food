import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent/'tarjeta-regalo'
def svg(name,h,fill,extra=''):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block;flex:none{extra}" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
W='#460e20';C='#f4ece4'
def head(n,dark=False):
    col=C if dark else W
    return f'''<div class="head">
  <div class="logo">{svg("isotipo",58,col)}{svg("asolaz",22,col)}</div>
</div>'''
FLAME='<svg class="fl" viewBox="0 0 20 28"><path d="M10 1c2 6 8 9 8 16a8 8 0 0 1-16 0c0-4 2-6 4-8c0 3 1 5 3 5c-1-5 0-9 1-13z" fill="#e8743b"/><path d="M10 12c1 3 4 5 4 8a4 4 0 0 1-8 0c0-2 1-3 2-4c0 1 1 2 2 2c-1-2 0-4 0-6z" fill="#ffd27a"/></svg>'
def product(n,tag,title,who,img,items,price,save,note,foot='',kit=''):
    li=''.join(f'<li>{i}</li>' for i in items)
    sv=f'<span class="save">Ahorras {save}</span>' if save else ''
    return f'''<section class="slide light">
{head(n)}
<div class="tag">{FLAME}{tag}</div>
<h2>{title}</h2>
{f'<p class="kit">{kit}</p>' if kit else ''}
<p class="who">{who}</p>
<div class="pic"><img src="img/{img}" alt=""></div>
<div class="info">
  <ul>{li}</ul>
  <div class="price"><b>{price}</b>{sv}<span class="note">{note}</span></div>
</div>
{foot}
</section>'''
slides=[]
# 1 cover
slides.append(f'''<section class="slide cover">
<svg class="scene" viewBox="0 0 1080 1350" aria-hidden="true">
 <defs>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffcf87" stop-opacity=".55"/><stop offset=".35" stop-color="#e8743b" stop-opacity=".22"/><stop offset="1" stop-color="#460e20" stop-opacity="0"/></radialGradient>
  <radialGradient id="core" cx="50%" cy="70%" r="60%"><stop offset="0" stop-color="#fff8e6"/><stop offset=".45" stop-color="#ffd27a"/><stop offset=".8" stop-color="#f08a3c"/><stop offset="1" stop-color="#d9532b" stop-opacity=".0"/></radialGradient>
  <linearGradient id="wax" x1="0" x2="1"><stop offset="0" stop-color="#c9b3a6"/><stop offset=".35" stop-color="#f4ece4"/><stop offset=".6" stop-color="#fbf4ee"/><stop offset="1" stop-color="#b89f92"/></linearGradient>
  <linearGradient id="waxlit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd9a6" stop-opacity=".75"/><stop offset=".4" stop-color="#ffd9a6" stop-opacity="0"/></linearGradient>
  <radialGradient id="floor" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffb978" stop-opacity=".35"/><stop offset="1" stop-color="#ffb978" stop-opacity="0"/></radialGradient>
 </defs>
 <rect width="1080" height="1350" fill="#2b0812"/>
 <circle cx="540" cy="880" r="640" fill="url(#glow)"/>
 <g id="bokeh"></g>
 <g transform="translate(540 1230) scale(.8) translate(-540 -1230)">
 <ellipse cx="540" cy="1215" rx="330" ry="46" fill="url(#floor)"/>
 <ellipse cx="540" cy="1196" rx="150" ry="22" fill="#1a0409" opacity=".7"/>
 <path d="M410 760 Q410 742 430 738 L650 738 Q670 742 670 760 L670 1180 Q670 1200 540 1200 Q410 1200 410 1180 Z" fill="url(#wax)"/>
 <path d="M410 760 Q410 742 430 738 L650 738 Q670 742 670 760 L670 1180 Q670 1200 540 1200 Q410 1200 410 1180 Z" fill="url(#waxlit)"/>
 <ellipse cx="540" cy="752" rx="130" ry="22" fill="#fff6ee"/>
 <ellipse cx="540" cy="754" rx="112" ry="15" fill="#f3d9bf"/>
 <path d="M452 756 q-4 40 6 70 q8 22 -2 40 q-6 14 4 30" fill="none" stroke="#fffaf4" stroke-width="13" stroke-linecap="round" opacity=".9"/>
 <path d="M626 758 q6 30 -2 52 q-6 18 4 30" fill="none" stroke="#fffaf4" stroke-width="11" stroke-linecap="round" opacity=".8"/>
 <path d="M540 752 l0 -30" stroke="#2a1a14" stroke-width="5" stroke-linecap="round"/>
 <g class="flame">
  <path d="M540 470 C560 560 604 610 604 668 C604 708 576 730 540 730 C504 730 476 708 476 668 C476 610 520 560 540 470Z" fill="url(#core)"/>
  <path d="M540 590 C550 630 572 650 572 680 C572 700 558 714 540 714 C522 714 508 700 508 680 C508 650 530 630 540 590Z" fill="#fffdf6" opacity=".95"/>
  <ellipse cx="540" cy="718" rx="12" ry="8" fill="#7aa6d9" opacity=".7"/>
 </g>
 </g>
</svg>
<div class="cover-top">
  <div class="logo">{svg("isotipo",58,C)}{svg("asolaz",22,C)}</div>
</div>
<div class="cover-text">
  <p class="kick">7 de diciembre · Noche de velitas</p>
  <h1>Hoy es día de encender la llama…</h1>
  <p class="sub">y no hablo solo de la vela.</p>
</div>
<div class="swipe">Desliza y prende la tuya →</div>
</section>''')
# 2 vela
slides.append(product(2,'Empieza por aquí','La vela que se enciende en la piel',
 'Cómo se usa: préndela 10 minutos, apágala, prueba la cera en el dorso de la mano y viértela sobre la piel.',
 'vela.webp',['Vela para masajes corporales Elixir','Aroma amaderado · 30 g','Para un ritual a solas o para dos'],
 '$ 38.200','', 'Incluye sorpresas en la caja'))
# 3 a fuego lento
slides.append(product(3,'Receta para encender sin prisa','A fuego lento',
 'Para quien tiene curiosidad por explorar el deseo a su ritmo, sin obligaciones.',
 'a-fuego-lento.webp',['Vela para masajes Elixir, amaderada','Óleo bifásico Elixir · 150 ml','Triple Tip, vibrador externo Camtoyz'],
 '$ 129.650','','Envío gratis<br>Incluye sorpresas en la caja',kit='Una receta A Solaz: el kit para encender el deseo sin prisa.'))
# 4 cocina para una
slides.append(product(4,'Si la llama es contigo','Cocina para una',
 'Para conocer tu cuerpo a solas, sin prisa y sin presión.',
 'cocina-para-una.webp',['HyperBullet, bala vibradora con app','Lubricante piel sensible Elixir · 250 ml','Frequency, vibrador líquido Elixir','Vela para masajes + limpiador de obsequio'],
 '$ 173.781','','Envío gratis<br>Incluye sorpresas en la caja',kit='Una receta A Solaz: el kit con todo para disfrutarte.'))
# 5 a papaya puesta
slides.append(product(5,'Para encenderla entre dos','A papaya puesta',
 'Para dos mujeres que quieren explorar juntas, sin guion.',
 'a-papaya-puesta.webp',['5 Play, bala vibradora 5 en 1 CamToyz','Lubricante íntimo natural Elixir · 100 ml','Frequency, vibrador líquido Elixir','Limpiador de juguetes de obsequio'],
 '$ 160.080','','Envío gratis<br>Incluye sorpresas en la caja',kit='Una receta A Solaz: el kit con todo para explorar entre dos.'))
# 6 detalles para dos
slides.append(f'''<section class="slide light">
{head(6)}
<div class="tag">{FLAME}Detalles para encenderla en pareja</div>
<h2>Calor que se comparte</h2>
<p class="who">Dos pequeños para empezar con masajes y juego, a cualquier ritmo. Incluye sorpresas en la caja.</p>
<div class="duo">
  <div class="card"><div class="pic sq"><img src="img/oleo.webp" alt=""></div><h3>Óleo bifásico Elixir</h3><p>Uso externo, solo para masaje.</p><b>$ 30.800</b></div>
  <div class="card"><div class="pic sq"><img src="img/sab-caliente.webp" alt=""></div><h3>Lubricante saborizado sensación caliente</h3><p>Gel íntimo con efecto de calor. Eliges sabor y tamaño.</p><b>Desde $ 15.600</b></div>
</div>
</section>''')
# 7 close
slides.append(f'''<section class="slide close">
<div class="head"><div class="logo">{svg("isotipo",58,C)}{svg("asolaz",22,C)}</div></div>
<div class="closebody">
  <div class="box"><img src="img/caja-sello.jpg" alt=""></div>
  <div class="ct">
    <h2>¿No sabes cuál es tu receta?</h2>
    <p>Responde unas preguntas y te decimos cuál es la tuya. Gratis y sin dejar tu correo.</p>
    <div class="cta">Encuentra tu receta en asolaz.com</div>
    <ul class="trust"><li>Incluye sorpresas en la caja</li><li>Envío gratis desde $ 120.000</li><li>Envíos discretos a todo Colombia</li><li>Llega en caja de repostería, sin marca por fuera</li></ul>
  </div>
</div>
<div class="sign">{svg("bysusy",64,C)}</div>
</section>''')

css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#777;font-family:Archivo,Arial,sans-serif}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;margin:0 0 40px}
.head,.cover-top{position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center;z-index:2}
.logo{display:flex;align-items:center;gap:18px}
.count{font-weight:700;font-stretch:110%;font-size:22px;letter-spacing:.14em}
h1,h2,h3{font-stretch:125%;font-weight:900;text-transform:uppercase;line-height:1}
/* cover */
.cover .scene{position:absolute;inset:0}
.cover-text{position:absolute;left:72px;right:72px;top:180px;color:#f4ece4}
.kick{font-weight:700;font-stretch:110%;font-size:24px;letter-spacing:.24em;text-transform:uppercase;color:#ffcf9a}
.cover h1{margin-top:20px;font-size:78px;line-height:1.02;color:#f4ece4}
.sub{margin-top:22px;font-size:44px;font-style:italic;font-weight:400;color:#ffd9b0}
.swipe{position:absolute;right:72px;bottom:64px;font-weight:700;font-stretch:110%;font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:#ebd5cc}
/* product */
.light{background:#f4ece4;color:#2b1418}
.tag{position:absolute;left:72px;top:160px;display:inline-flex;align-items:center;gap:12px;padding:12px 24px;border-radius:999px;background:#460e20;color:#f4ece4;font-weight:700;font-stretch:110%;font-size:21px;letter-spacing:.14em;text-transform:uppercase}
.fl{width:20px;height:28px}
.light h2{position:absolute;left:72px;right:72px;top:236px;font-size:64px;color:#460e20}
.kit{position:absolute;left:72px;right:72px;top:322px;font-size:27px;line-height:1.3;font-weight:700;color:#c0485a}
.who{position:absolute;left:72px;right:72px;top:402px;font-size:29px;line-height:1.35;color:#4a2a30;max-width:880px}
.pic{position:absolute;left:72px;right:72px;top:500px;height:560px;border-radius:28px;overflow:hidden;background:#fff}
.pic img{width:100%;height:100%;object-fit:cover}
.info{position:absolute;left:72px;right:72px;bottom:64px;height:220px;display:grid;grid-template-columns:1fr auto;gap:40px;align-items:end}
.info ul{list-style:none;font-size:24px;line-height:1.5;color:#3a2228}
.info li{padding-left:24px;position:relative}
.info li::before{content:"";position:absolute;left:0;top:15px;width:9px;height:9px;border-radius:50%;background:#c0485a}
.price{text-align:right;display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.price b{font-stretch:115%;font-weight:900;font-size:56px;color:#460e20;white-space:nowrap}
.save{background:#c0485a;color:#fff;border-radius:999px;padding:8px 18px;font-weight:700;font-size:21px;white-space:nowrap}
.note{font-size:20px;line-height:1.35;color:#6f5a5c;white-space:nowrap;text-align:right}
.duo{position:absolute;left:72px;right:72px;top:500px;bottom:64px;display:grid;grid-template-columns:1fr 1fr;gap:32px}
.card{background:#fff;border-radius:28px;padding:24px 24px 28px;display:flex;flex-direction:column}
.pic.sq{position:relative;left:auto;right:auto;top:auto;height:auto;aspect-ratio:1;border-radius:18px}
.card h3{margin-top:22px;font-size:24px;line-height:1.1;color:#460e20}
.card p{margin-top:12px;font-size:21px;line-height:1.4;color:#4a2a30;flex:1}
.card b{margin-top:14px;font-stretch:115%;font-weight:900;font-size:40px;color:#460e20}
/* close */
.close{background:#460e20 url(img/patron-vino.png) center/220px auto repeat;color:#f4ece4}
.closebody{position:absolute;left:72px;right:72px;top:170px;bottom:180px;background:#460e20;border-radius:32px;padding:56px;display:flex;flex-direction:column;gap:40px;box-shadow:0 0 0 2px rgba(244,236,228,.15)}
.box{height:430px;border-radius:22px;overflow:hidden}.box img{width:100%;height:100%;object-fit:cover;object-position:center 40%}
.close h2{font-size:58px;line-height:1.02;color:#f4ece4}
.ct p{margin-top:22px;font-size:29px;line-height:1.4;color:#ebd5cc}
.cta{margin-top:30px;display:inline-block;background:#f4ece4;color:#460e20;border-radius:999px;padding:20px 34px;font-weight:800;font-stretch:110%;font-size:24px;letter-spacing:.12em;text-transform:uppercase}
.trust{margin-top:26px;list-style:none;font-size:22px;line-height:1.6;color:#ebd5cc}
.trust li::before{content:"· "}
.sign{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center}
'''
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Carrusel Día de velitas</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,400..900;1,100..125,400&display=swap" rel="stylesheet">
<style>
/* VOICE  warm, playful, intimate; A Solaz brand on every slide
   IDEA   Colombian Día de velitas: one lit candle becomes the thread through the recipes
   PICTURE cinematic lit candle on deep wine (cover); the shop's own product photos after
   COLOUR wine #460E20, cream #F4ECE4, flame amber #FFD27A/#E8743B, rose #C0485A accent
   TYPE   Archivo expanded 900 caps + Archivo
   LAYOUT 1080x1350 Instagram portrait slides, same header, tag, title, photo, price grid */
{css}</style></head><body>
{"".join(slides)}
<script>{{let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;let o="";for(let i=0;i<26;i++){{const x=80+r()*920,y=600+r()*600,rr=6+r()*26;o+=`<circle cx="${{x.toFixed(0)}}" cy="${{y.toFixed(0)}}" r="${{rr.toFixed(0)}}" fill="#ffcf87" opacity="${{(0.05+r()*0.14).toFixed(2)}}"/>`}}document.getElementById("bokeh").innerHTML=o;}}</script>
</body></html>'''
(here/'carrusel.html').write_text(html)
print('ok')
