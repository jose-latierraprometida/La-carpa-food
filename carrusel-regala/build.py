import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent/'tarjeta-regalo'
def svg(name,h,fill):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block;flex:none" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
W='#460e20';C='#f4ece4'
def head(col,center=False):
    return f'<div class="head{" c" if center else ""}"><div class="logo">{svg("isotipo",58,col)}{svg("asolaz",22,col)}</div></div>'
BOW='<svg class="bow" viewBox="0 0 28 24"><path d="M14 9C10 2 3 1 3 6s6 5 11 3zm0 0c4-7 11-8 11-3s-6 5-11 3z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><path d="M14 9l-5 13M14 9l5 13" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
def product(tag,title,line,img,items,price,note=''):
    li=''.join(f'<li>{i}</li>' for i in items)
    return f'''<section class="slide light">
{head(W)}
<div class="tag">{BOW}{tag}</div>
<div class="flow"><h2>{title}</h2>
<p class="who">{line}</p>
<div class="pic"><img src="img/{img}" alt=""></div>
<div class="info"><ul>{li}</ul>
<div class="price"><b>{price}</b>{f'<span class="note">{note}</span>' if note else ''}</div></div></div>
</section>'''
slides=[]
slides.append(f'''<section class="slide cover">
<img class="bg" src="img/portada-regalo.png" alt=""><div class="shade"></div>
{head(C,True)}
<div class="cover-text">
  <p class="kick">Regala una receta</p>
  <h1>Este año regala algo<br>que sí van a usar.</h1>
  <p class="sub">Una receta. Pero no de cocina. 😏</p>
</div>
<div class="swipe">Desliza →</div>
</section>''')
slides.append(product('Para el amigo secreto','Se me hace agua la boca','Para quedar bien sin gastar de más.','se-me-hace-agua-la-boca.webp',
  ['Lubricante íntimo natural Elixir, 100 ml','Óleo bifásico Elixir','La receta impresa'],'$ 53.000'))
slides.append(product('Para tu pareja','A fuego lento','Para encender sin prisa, entre dos.','a-fuego-lento.webp',
  ['Vela para masajes Elixir, amaderada','Óleo bifásico Elixir','Triple Tip, vibrador externo Camtoyz'],'$ 129.650','Envío gratis'))
slides.append(product('El regalo grande','Como agua para chocolate','Para darte el gusto, o dárselo a alguien.','como-agua-para-chocolate.webp',
  ['Satisfyer Pro 2 Gen 3 con app','Lubricante íntimo natural Elixir','Limpiador de juguetes de obsequio'],'$ 311.243','Envío gratis'))
slides.append(f'''<section class="slide arrive">
<img class="bg" src="img/cajas-arbol.jpg" alt=""><div class="shade"></div>
{head(C)}
<div class="tag">{BOW}Así llega</div>
<div class="arrive-text">
  <h2>Nadie se entera.</h2>
  <p>Caja de repostería, sin marca por fuera.</p>
  <p class="hl">Envoltura y tarjeta gratis.</p>
</div>
</section>''')
slides.append(f'''<section class="slide close">
{head(C)}
<div class="closebody">
  <h2>¿Lo quieres antes del 24?</h2>
  <div class="dl">
    <div><span>Medellín</span><b>Pide hasta el miércoles 16</b></div>
    <div><span>Otras ciudades</span><b>Pide ya: tarda de 3 a 8 días hábiles</b></div>
  </div>
  <div class="cta">Link en la bio · asolaz.com</div>
</div>
<div class="sign">{svg("bysusy",64,C)}</div>
</section>''')
css='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#777;font-family:Archivo,Arial,"Noto Color Emoji",sans-serif}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;margin:0 0 40px}
.head{position:absolute;left:72px;right:72px;top:64px;display:flex;align-items:center;z-index:2}
.head.c{justify-content:center}
.logo{display:flex;align-items:center;gap:18px}
h1,h2{font-stretch:125%;font-weight:900;text-transform:uppercase;line-height:1}
/* cover */
.cover{background:#460e20}
.cover .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 50%}
.cover .shade{position:absolute;inset:0;background:radial-gradient(ellipse 80% 55% at 50% 50%,rgba(46,9,21,.86) 0%,rgba(46,9,21,.74) 55%,rgba(46,9,21,.58) 100%)}
.cover .head{z-index:3}
.cover-text{text-shadow:0 2px 18px rgba(30,5,12,.6);position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;color:#f4ece4;z-index:2}
.kick{font-size:20px;letter-spacing:.42em;text-transform:uppercase;color:rgba(244,236,228,.7)}
.cover h1{margin-top:40px;font-size:68px;font-weight:300;font-stretch:100%;text-transform:none;line-height:1.15;letter-spacing:-.01em}
.sub{margin-top:30px;font-size:34px;font-style:italic;font-weight:300;color:rgba(244,236,228,.8)}
.swipe{position:absolute;left:0;right:0;bottom:64px;text-align:center;font-size:18px;letter-spacing:.36em;text-transform:uppercase;color:rgba(244,236,228,.65);z-index:2}
/* product */
.light{background:#f4ece4;color:#2b1418}
.tag{position:absolute;left:72px;top:160px;display:inline-flex;align-items:center;gap:12px;padding:12px 24px;border-radius:999px;background:#460e20;color:#f4ece4;font-weight:700;font-stretch:110%;font-size:21px;letter-spacing:.14em;text-transform:uppercase}
.bow{width:26px;height:22px;color:#f4ece4}
.flow{position:absolute;left:72px;right:72px;top:236px;bottom:64px;display:flex;flex-direction:column}
.light h2{font-size:62px;color:#460e20}
.who{margin-top:20px;font-size:30px;line-height:1.35;font-weight:700;color:#c0485a}
.light .pic{flex:1;margin:32px 0 36px;border-radius:28px;overflow:hidden;background:#fff}
.pic img{width:100%;height:100%;object-fit:cover}
.info{display:grid;grid-template-columns:1fr auto;gap:40px;align-items:end}
.info ul{list-style:none;font-size:25px;line-height:1.55;color:#3a2228}
.info li{padding-left:24px;position:relative}
.info li::before{content:"";position:absolute;left:0;top:16px;width:9px;height:9px;border-radius:50%;background:#c0485a}
.price{display:flex;flex-direction:column;align-items:flex-end;gap:10px}
.price b{font-stretch:115%;font-weight:900;font-size:58px;color:#460e20;white-space:nowrap}
.note{background:#c0485a;color:#fff;border-radius:999px;padding:8px 18px;font-weight:700;font-size:21px;white-space:nowrap}
/* arrive */
.arrive{background:#1c0b08;color:#f4ece4}
.arrive .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 60%}
.arrive .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,8,10,.55) 0%,rgba(28,8,10,0) 22%,rgba(28,8,10,0) 50%,rgba(40,8,16,.88) 80%,rgba(40,8,16,.95) 100%)}
.arrive .tag{z-index:2;background:#f4ece4;color:#460e20}
.arrive .tag .bow{color:#460e20}
.arrive-text{position:absolute;left:72px;right:72px;bottom:80px;z-index:2}
.arrive h2{font-size:80px;color:#f4ece4}
.arrive p{margin-top:24px;font-size:34px;line-height:1.35;color:#f4ece4}
.arrive p.hl{margin-top:10px;font-weight:700;color:#ffc9cf}
/* close */
.close{background:#460e20 url(img/patron-vino.png) center/220px auto repeat;color:#f4ece4}
.closebody{position:absolute;left:72px;right:72px;top:200px;bottom:200px;background:#460e20;border-radius:32px;padding:72px 64px;display:flex;flex-direction:column;justify-content:center;gap:56px;box-shadow:0 0 0 2px rgba(244,236,228,.15)}
.close h2{font-size:70px;line-height:1.02}
.dl{display:flex;flex-direction:column;gap:34px}
.dl div{border-left:4px solid #c0485a;padding-left:28px}
.dl span{display:block;font-size:20px;letter-spacing:.3em;text-transform:uppercase;color:rgba(244,236,228,.65)}
.dl b{display:block;margin-top:10px;font-size:38px;line-height:1.2;font-weight:700}
.cta{align-self:flex-start;background:#f4ece4;color:#460e20;border-radius:999px;padding:22px 38px;font-weight:800;font-stretch:110%;font-size:25px;letter-spacing:.12em;text-transform:uppercase}
.sign{position:absolute;left:0;right:0;bottom:80px;display:flex;justify-content:center}
'''
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Carrusel Regala una receta</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,100..900;1,100..125,100..400&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{"".join(slides)}</body></html>'''
(here/'carrusel.html').write_text(html); print('ok')
