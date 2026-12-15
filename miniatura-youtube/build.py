import re, pathlib
here=pathlib.Path(__file__).parent; logos=here.parent/'tarjeta-regalo'
def svg(name,h,fill):
    t=(logos/f'logo-{name}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',t).group(1); w0,h0=map(float,vb.split()[2:])
    d=re.search(r' d="([^"]+)"',t).group(1)
    return f'<svg viewBox="{vb}" style="height:{h}px;width:{h*w0/h0:.1f}px;display:block;flex:none" aria-hidden="true"><path fill-rule="evenodd" fill="{fill}" d="{d}"/></svg>'
C='#f4ece4'
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,100..900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Archivo,Arial,sans-serif}}
.t{{width:1280px;height:720px;position:relative;overflow:hidden;background:#1a0a0e}}
.t img{{position:absolute;height:740px;left:190px;top:-10px}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,8,18,1) 0%,rgba(40,8,18,.97) 36%,rgba(40,8,18,.6) 44%,rgba(40,8,18,0) 54%),linear-gradient(0deg,rgba(40,8,18,.55) 0%,rgba(40,8,18,0) 30%)}}
.logo{{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:14px}}
.txt{{position:absolute;left:64px;top:200px;width:540px;color:{C}}}
.kick{{font-weight:700;font-stretch:110%;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:#ffc9cf}}
h1{{white-space:nowrap;margin-top:18px;font-stretch:125%;font-weight:900;font-size:70px;line-height:1;text-transform:uppercase}}
.who{{margin-top:26px;font-size:30px;font-weight:400;color:rgba(244,236,228,.85)}}
.ep{{position:absolute;left:64px;bottom:60px;display:flex;align-items:center;gap:16px;background:{C};color:#460e20;border-radius:999px;padding:12px 30px 12px 12px;font-weight:900;font-stretch:115%;font-size:26px;text-transform:uppercase;letter-spacing:.04em}}
.ep i{{width:52px;height:52px;border-radius:50%;background:#460e20;display:grid;place-items:center}}
.ep i::after{{content:"";border-left:16px solid {C};border-top:10px solid transparent;border-bottom:10px solid transparent;margin-left:5px}}
</style></head><body>
<div class="t">
<img src="img/anfitrionas-cocina.jpg" alt=""><div class="shade"></div>
<div class="logo">{svg("isotipo",50,C)}{svg("asolaz",19,C)}</div>
<div class="txt">
  <p class="kick">Al pan pan y al vino vino</p>
  <h1>Sanación y<br>sexualidad.</h1>
  <p class="who">Con Susy y Aleja</p>
</div>
<div class="ep"><i></i>Episodio 1</div>
</div></body></html>'''
(here/'miniatura.html').write_text(html); print('ok')
