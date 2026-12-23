import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent/'tarjeta-regalo'
def svg(name,h,fill):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block;flex:none" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
C='#f4ece4'
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,100..125,100..900;1,100..125,100..400&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Archivo,Arial,sans-serif}}
.s{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#2e0915;color:{C};text-align:center}}
.s img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 50%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,9,21,.55) 0%,rgba(46,9,21,.86) 28%,rgba(46,9,21,.9) 62%,rgba(46,9,21,.45) 85%,rgba(46,9,21,.7) 100%)}}
.logo{{position:absolute;top:290px;left:0;right:0;display:flex;justify-content:center;gap:16px;align-items:center}}
.body{{position:absolute;left:110px;right:110px;top:520px}}
.kick{{font-size:24px;letter-spacing:.42em;text-transform:uppercase;color:rgba(244,236,228,.72)}}
h1{{margin-top:44px;font-size:150px;font-weight:300;letter-spacing:-.02em;line-height:1}}
.p{{margin-top:56px;font-size:40px;font-weight:300;line-height:1.45;color:rgba(244,236,228,.92)}}
.p b{{font-weight:600}}
.line{{width:90px;height:2px;background:#c0485a;margin:64px auto 0}}
.close{{margin-top:56px;font-size:38px;font-style:italic;font-weight:300;color:#ffc9cf}}
.sign{{position:absolute;left:0;right:0;bottom:420px;display:flex;flex-direction:column;align-items:center;gap:26px}}
.fn{{font-size:24px;letter-spacing:.42em;text-transform:uppercase;color:rgba(244,236,228,.85)}}
</style></head><body>
<div class="s">
<img src="img/portada-regalo.png" alt=""><div class="shade"></div>
<div class="logo">{svg("isotipo",64,C)}{svg("asolaz",24,C)}</div>
<div class="body">
  <p class="kick">25 de diciembre</p>
  <h1>Gracias.</h1>
  <p class="p">Por abrirnos la puerta de tu casa, por las preguntas sin pena y por cada caja que llegó sin que nadie se enterara.</p>
  <div class="line"></div>
  <p class="close">Este año lo confirmamos juntas:<br>nadie nace aprendida.</p>
</div>
<div class="sign"><p class="fn">Feliz Navidad</p>{svg("bysusy",88,C)}</div>
</div></body></html>'''
(here/'historia.html').write_text(html); print('ok')
