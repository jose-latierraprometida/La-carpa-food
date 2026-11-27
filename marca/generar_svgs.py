"""Genera los SVG de la marca Tía Alba (isotipo, logos) con texto convertido a trazos."""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

ROJO = "#C8161D"
CREMA = "#FBF3E4"
VERDE = "#1F6B3A"
TINTO = "#2B1A12"
MAIZ = "#F2B233"

FONTS = {
    "shrikhand": TTFont(os.path.join(HERE, "Shrikhand.woff")),
    "brico": TTFont(os.path.join(HERE, "Brico.woff")),
}


def text_path(text, font, size, x=0, y=0, tracking=0.0, anchor="start"):
    """Devuelve (d, ancho) del texto como trazo SVG. y = línea base."""
    f = FONTS[font]
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    s = size / upm
    hmtx = f["hmtx"]
    names = [cmap.get(ord(c), ".notdef") for c in text]
    adv = [hmtx[n][0] * s + tracking * size for n in names]
    width = sum(adv) - (tracking * size if names else 0)
    if anchor == "middle":
        x -= width / 2
    elif anchor == "end":
        x -= width
    pen = SVGPathPen(gs)
    cx = x
    for n, a in zip(names, adv):
        tp = TransformPen(pen, (s, 0, 0, -s, cx, y))
        gs[n].draw(tp)
        cx += a
    return pen.getCommands(), width


def arc_text(text, font, size, cx, cy, r, start_deg, tracking=0.0, outward=True):
    """Texto sobre un arco (para el sello). start_deg: centro del texto en grados (0 = arriba)."""
    f = FONTS[font]
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; hmtx = f["hmtx"]
    names = [cmap.get(ord(c), ".notdef") for c in text]
    adv = [hmtx[n][0] * s + tracking * size for n in names]
    total = sum(adv) - tracking * size
    ang_total = total / r
    direction = 1 if outward else -1
    a = math.radians(start_deg) - direction * ang_total / 2
    pen = SVGPathPen(gs)
    for n, w in zip(names, adv):
        gw = hmtx[n][0] * s
        mid = a + direction * (gw / 2) / r
        px = cx + r * math.sin(mid)
        py = cy - r * math.cos(mid)
        rot = mid if outward else mid + math.pi
        c, si = math.cos(rot), math.sin(rot)
        # glifo local: x de -gw/2..gw/2, base en 0; escalar y rotar
        ox, oy = -gw / 2, (size * 0.35 if outward else size * 0.35)
        # matriz: rotación * (escala con y invertida) + traslación
        m = (s * c, s * si, s * si * -1 * -1, 0, 0, 0)
        a11, a12 = c * s, si * s
        a21, a22 = si * s, -c * s
        # local point (u,v) font units -> (ox + u*s, oy - v*s) rotated
        tx = px + c * ox - si * oy
        ty = py + si * ox + c * oy
        tp = TransformPen(pen, (c * s, si * s, si * s, -c * s, tx, ty))
        gs[n].draw(tp)
        a += direction * w / r
    return pen.getCommands()


# ---------- ISOTIPO: "la guiñada" ----------

def face(fg=ROJO, bg=CREMA):
    """Rostro sobre un viewBox 0..200. Fondo de pelo/insignia = fg, cara = bg."""
    return f'''
  <g class="cara">
    <!-- oreja y arete -->
    <circle cx="151" cy="118" r="11" fill="{bg}"/>
    <path d="M148 113 q6 1 5 7" fill="none" stroke="{fg}" stroke-width="3" stroke-linecap="round"/>
    <circle cx="153" cy="141" r="7.5" fill="none" stroke="{bg}" stroke-width="4.5"/>
    <!-- cara -->
    <path d="M52 104 C52 68 148 68 148 104 C148 140 128 166 100 166 C72 166 52 140 52 104 Z" fill="{bg}"/>
    <!-- contorno del pelo -->
    <g fill="{bg}" stroke="{bg}" stroke-width="9">
      <circle cx="60" cy="84" r="20"/>
      <circle cx="78" cy="64" r="22"/>
      <circle cx="104" cy="57" r="24"/>
      <circle cx="130" cy="66" r="21"/>
      <circle cx="147" cy="88" r="16"/>
      <circle cx="51" cy="106" r="11"/>
    </g>
    <!-- pelo: nube de rizos -->
    <g fill="{fg}">
      <circle cx="60" cy="84" r="20"/>
      <circle cx="78" cy="64" r="22"/>
      <circle cx="104" cy="57" r="24"/>
      <circle cx="130" cy="66" r="21"/>
      <circle cx="147" cy="88" r="16"/>
      <circle cx="51" cy="106" r="11"/>
      <path d="M62 92 C82 98 104 84 116 74 C122 84 134 90 146 92 L146 70 L62 70 Z"/>
    </g>
    <!-- mechón -->
    <path d="M86 92 C96 90 106 84 114 76" fill="none" stroke="{bg}" stroke-width="3.2" stroke-linecap="round" opacity="0"/>
    <!-- rizos internos -->
    <g fill="none" stroke="{bg}" stroke-width="3" stroke-linecap="round">
      <path d="M70 70 q8 -10 18 -6"/>
      <path d="M98 50 q10 -6 18 2"/>
      <path d="M128 60 q8 0 11 8"/>
    </g>
    <!-- cejas -->
    <g fill="none" stroke="{fg}" stroke-width="3.6" stroke-linecap="round">
      <path d="M70 101 q9 -7 19 -2"/>
      <path d="M110 99 q10 -6 20 1"/>
    </g>
    <!-- ojo abierto -->
    <ellipse cx="80" cy="113" rx="5.6" ry="6.8" fill="{fg}"/>
    <circle cx="82" cy="110.5" r="1.8" fill="{bg}"/>
    <!-- ojo guiñando -->
    <path d="M109 114 q10 -8 21 0" fill="none" stroke="{fg}" stroke-width="4" stroke-linecap="round"/>
    <path d="M130 114 l4 -3 M129.5 115 l4.5 1" fill="none" stroke="{fg}" stroke-width="2.4" stroke-linecap="round"/>
    <!-- nariz -->
    <path d="M99 114 q-6 12 1 14 q4 1 6 -2" fill="none" stroke="{fg}" stroke-width="3.2" stroke-linecap="round"/>
    <!-- boca abierta riendo -->
    <path d="M77 136 Q100 142 124 134 Q120 160 100 161 Q81 160 77 136 Z" fill="{fg}"/>
    <path d="M80 138.5 Q100 143.5 121 137 L120 141.5 Q100 148 81.5 143 Z" fill="{bg}"/>
    <path d="M90 156 Q100 149 111 155 Q105 160 100 160 Q94 160 90 156 Z" fill="{bg}" opacity=".35"/>
    <!-- hoyuelos -->
    <g fill="none" stroke="{fg}" stroke-width="3" stroke-linecap="round">
      <path d="M128 130 q5 5 2 12"/>
      <path d="M73 131 q-4 5 -1 11"/>
    </g>
  </g>'''


def isotipo(fg=ROJO, bg=CREMA, ring=True):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="Isotipo Tía Alba">
  <circle cx="100" cy="100" r="96" fill="{fg}"/>
  {face(fg, bg)}
  {f'<circle cx="100" cy="100" r="88" fill="none" stroke="{bg}" stroke-width="2.5" stroke-dasharray="1 7" stroke-linecap="round"/>' if ring else ''}
</svg>'''


def wordmark_paths(color, x, y, size, anchor="start"):
    d, w = text_path("Tía Alba", "shrikhand", size, x, y, anchor=anchor, tracking=0.005)
    return f'<path d="{d}" fill="{color}"/>', w


def logo_horizontal(fg=ROJO, bg=CREMA, sub=TINTO, transparent=True):
    # isotipo 0..200, palabra a la derecha
    wm, w = wordmark_paths(fg, 232, 118, 92)
    la, _ = text_path("LA", "brico", 22, 236, 44, tracking=0.25)
    sub1, w1 = text_path("COCINA PAISA · MEDELLÍN", "brico", 19, 236, 160, tracking=0.16)
    total = 236 + max(w, w1) + 12
    back = "" if transparent else f'<rect width="{total}" height="200" fill="{bg}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total:.0f} 200" role="img" aria-label="La Tía Alba, cocina paisa">
  {back}
  <g>{isotipo(fg, bg).split('>',1)[1].rsplit('</svg>',1)[0]}</g>
  <path d="{la}" fill="{sub}"/>
  {wm}
  <path d="{sub1}" fill="{sub}"/>
</svg>'''


def logo_vertical(fg=ROJO, bg=CREMA, sub=TINTO):
    W = 420
    wm, w = wordmark_paths(fg, W / 2, 300, 96, anchor="middle")
    sub1, _ = text_path("COCINA PAISA", "brico", 20, W / 2, 344, tracking=0.22, anchor="middle")
    iso = isotipo(fg, bg).split('>', 1)[1].rsplit('</svg>', 1)[0]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 360" role="img" aria-label="La Tía Alba, cocina paisa">
  <g transform="translate({W/2-100} 0)">{iso}</g>
  {wm}
  <path d="{sub1}" fill="{sub}"/>
</svg>'''


def sello(fg=ROJO, bg=CREMA):
    top = arc_text("LA TÍA ALBA", "brico", 25, 160, 160, 128, 0, tracking=0.2)
    bot = arc_text("¿YA COMIÓ, MIJO?", "brico", 17, 160, 160, 136, 180, tracking=0.18, outward=False)
    iso = face(fg, bg)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" role="img" aria-label="Sello La Tía Alba">
  <circle cx="160" cy="160" r="156" fill="{fg}"/>
  <circle cx="160" cy="160" r="108" fill="none" stroke="{bg}" stroke-width="2"/>
  <circle cx="160" cy="160" r="150" fill="none" stroke="{bg}" stroke-width="2"/>
  <path d="{top}" fill="{bg}"/>
  <path d="{bot}" fill="{bg}"/>
  <g fill="{bg}"><circle cx="34" cy="160" r="4"/><circle cx="286" cy="160" r="4"/></g>
  <g transform="translate(160 162) scale(1.12) translate(-100 -100)">{iso}</g>
</svg>'''


files = {
    "isotipo-rojo.svg": isotipo(),
    "isotipo-verde.svg": isotipo(VERDE, CREMA),
    "isotipo-tinto.svg": isotipo(TINTO, MAIZ),
    "logo-horizontal.svg": logo_horizontal(),
    "logo-horizontal-negativo.svg": logo_horizontal(CREMA, ROJO, CREMA),
    "logo-vertical.svg": logo_vertical(),
    "sello.svg": sello(),
}
# El negativo: isotipo crema con cara roja
files["logo-horizontal-negativo.svg"] = logo_horizontal(CREMA, ROJO, MAIZ)
files["isotipo-negativo.svg"] = isotipo(CREMA, ROJO)
files["sello-verde.svg"] = sello(CREMA, VERDE)
for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
print("ok", list(files))
