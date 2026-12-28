import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent.parent/'tarjeta-regalo'
def svg(name,h,fill):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
W='#460e20';C='#f4ece4';R='#c0485a'
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,100..900;1,100..125,100..400&family=Caveat:wght@600&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#777;font-family:Archivo,"Noto Color Emoji",sans-serif}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{W}}}
.slide::before{{content:"";position:absolute;inset:0;background:url(../patron-vino.png) center/300px repeat;opacity:.12}}
.note{{position:absolute;left:90px;right:90px;top:120px;bottom:150px;background:#fbf6f0;border-radius:44px;box-shadow:0 30px 80px rgba(0,0,0,.35);padding:60px 70px;color:#2b1418}}
.top{{display:flex;justify-content:space-between;align-items:center;color:{R};font-size:30px;font-weight:600;margin-bottom:46px}}
.top span:last-child{{font-weight:400;opacity:.8}}
.kick{{font-size:22px;letter-spacing:.3em;text-transform:uppercase;color:#9a7a80}}
h1{{font-stretch:125%;font-weight:900;text-transform:uppercase;font-size:78px;line-height:1.02;margin:22px 0 12px;color:{W}}}
.date{{font-size:24px;color:#9a8588;margin-bottom:64px}}
.l{{font-size:40px;line-height:1.3;margin-bottom:46px;display:flex;gap:18px}}
.box{{flex:none;width:46px;height:46px;border:3px solid {R};border-radius:50%;margin-top:6px;display:grid;place-items:center}}
.box.ok{{background:{R}}}
.box.ok::after{{content:"";width:12px;height:20px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(45deg) translate(-1px,-2px)}}
s{{text-decoration-color:{R};text-decoration-thickness:4px;color:#9a8588}}
.hand{{font-family:Caveat,cursive;color:{R};font-size:54px;line-height:1.05;display:block;margin-top:2px}}
.stamp{{position:absolute;right:56px;bottom:56px;transform:rotate(-8deg);border:4px solid {R};color:{R};border-radius:14px;padding:12px 22px;font-weight:800;font-size:28px;letter-spacing:.08em;text-transform:uppercase}}
.logo{{position:absolute;top:44px;left:0;right:0;display:flex;justify-content:center}}
.lab{{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:{C};opacity:.8}}
</style></head><body>
<section class="slide">
<div class="logo">{svg("asolaz",40,C)}</div>
<div class="note">
<div class="top"><span>‹ Notas</span><span>Listo</span></div>
<div class="kick">Inocentada #1 · Primera cita</div>
<h1>Plan para la<br>primera cita</h1>
<div class="date">28 de diciembre · 6:12 p. m.</div>
<div class="l"><span class="box"></span><div><s>Almorzar bandeja paisa 🫠</s><span class="hand">¡Pásala por inocente! 😇<br>Mejor algo liviano</span></div></div>
<div class="l"><span class="box ok"></span><div>Frijoles, chicharrón y pasión no combinan</div></div>
<div class="l"><span class="box ok"></span><div>Chicle en la cartera 😉</div></div>
<div class="l"><span class="box ok"></span><div>El postre… después 😏</div></div>
<div class="stamp">¡Corregido!</div>
</div>
<div class="lab">Desliza →</div>
</section></body></html>'''
(here/'alt.html').write_text(html)
