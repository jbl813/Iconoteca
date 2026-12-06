#!/usr/bin/env python3
"""Iconoteca — motor de estilos.
Gera 10 estilos a partir dos SVGs-fonte Lineal Color em
source/svg/<categoria>/ (2436 conceitos, 60 categorias por catalogo.json):
 1 lineal-color  original (contorno #1B2433 sw6, cores chapadas, sombra/luz)
 2 flat-black    silhueta sólida #000000, detalhes vazados (evenodd, shapely)
 3 flat-white    igual ao 2, mas #FFFFFF
 4 outline-black só linhas #000000, fill none, stroke-width 8
 5 outline-white igual ao 4, mas #FFFFFF
 6 flat-color    cores chapadas da paleta Lineal Color, SEM contorno
 7 neon          cores neon, contorno e detalhes #FFFFFF
 8 pastel        estrutura Lineal Color, paleta pastel
 9 duotone       só dois tons por ícone (claro + escuro da família),
                 contorno #1B2433 sw6, sem faixa de luz e sem faísca
10 gradient      preenchimentos com gradiente linear (claro -> base)
                 via <linearGradient> em <defs>, contorno #1B2433 sw6
O underlay dos traços duplos (double_line/double_path) é preservado nos
estilos 1, 7, 8, 9 e 10. star-empty nos estilos flat (2/3) é um ANEL.
Uso: python3 engine.py [--styles 1 2 ...] [--icons a b ...] [--test]
Saída: styles/<slug>/svg/ e styles/<slug>/png/
"""
import os, re, math, sys
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon, MultiPolygon, LineString
from shapely.ops import unary_union
from shapely import make_valid

STYLES = {
    1: "lineal-color", 2: "flat-black", 3: "flat-white",
    4: "outline-black", 5: "outline-white", 6: "flat-color",
    7: "neon", 8: "pastel", 9: "duotone", 10: "gradient",
}
SLUG_TO_NUM = {v: k for k, v in STYLES.items()}

def star5_points(cx, cy, R, r):
    pts = []
    for i in range(10):
        rad = R if i % 2 == 0 else r
        ang = math.radians(-90 + i * 36)
        pts.append((round(cx + rad * math.cos(ang), 1),
                    round(cy + rad * math.sin(ang), 1)))
    return pts

def star5_path(cx, cy, R, r):
    pts = star5_points(cx, cy, R, r)
    d = f"M {pts[0][0]} {pts[0][1]} " + " ".join(f"L {x} {y}" for x, y in pts[1:]) + " Z"
    return d, pts

def spark_path(cx, cy, s):
    k = 0.16
    return (
        f"M {cx} {cy-s} "
        f"Q {cx+s*k} {cy-s*k} {cx+s} {cy} "
        f"Q {cx+s*k} {cy+s*k} {cx} {cy+s} "
        f"Q {cx-s*k} {cy+s*k} {cx-s} {cy} "
        f"Q {cx-s*k} {cy-s*k} {cx} {cy-s} Z"
    )

def _polys_of(g):
    """Todos os Polygons dentro de g (recursivo, atravessa
    GeometryCollections)."""
    if g is None or g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if hasattr(g, "geoms"):
        out = []
        for h in g.geoms:
            out += _polys_of(h)
        return out
    return []

def polygonal(g):
    """Só a parte poligonal de g. O make_valid do shapely 2.x devolve
    GeometryCollection (com linhas/pontos) para polígonos inválidos; o
    resto do motor só sabe lidar com polígonos."""
    if g is None or g.is_empty:
        return None
    if isinstance(g, (Polygon, MultiPolygon)):
        return g
    ps = _polys_of(g)
    if not ps:
        return None
    if len(ps) == 1:
        return ps[0]
    return MultiPolygon(ps)

def valid(g):
    """Repara geometrias inválidas (ex.: balão com rabinho que se toca)
    e descarta as partes não-poligonais do reparo."""
    if g is None:
        return None
    try:
        g = make_valid(g) if not g.is_valid else g
    except Exception:
        pass
    return polygonal(g)

STYLES_DIR = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(STYLES_DIR)  # raiz do repo iconoteca/
SRC = os.path.join(BASE, "source", "svg")
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)

OUTLINE = "#1B2433"
WHITE = "#FFFFFF"

FAMS_P1 = {
    "azul":     ("#5B7CFA", "#3F5BD6", "#BBCBFF"),
    "vermelho": ("#F25C66", "#CC3A47", "#FFB3B8"),
    "amarelo":  ("#FFC53D", "#E6A010", "#FFE59A"),
    "verde":    ("#35C98A", "#1F9E69", "#A6F0CC"),
    "laranja":  ("#FF8A3D", "#DB6A1F", "#FFC9A3"),
    "roxo":     ("#9B6BFF", "#7447D6", "#D6C2FF"),
    "ciano":    ("#2BC4E0", "#1799B3", "#A5EBF7"),
    "rosa":     ("#FF74B1", "#D9508E", "#FFC2DD"),
}
NEON = {
    "azul":     ("#00C2FF", "#0077FF", "#9BE8FF"),
    "vermelho": ("#FF3B5C", "#C40E2E", "#FF9AA8"),
    "amarelo":  ("#FFD60A", "#CC9A00", "#FFF3A0"),
    "verde":    ("#00E676", "#00A651", "#A5FFC9"),
    "laranja":  ("#FF6D00", "#DB4A00", "#FFB27A"),
    "roxo":     ("#B967FF", "#7B2FE0", "#D9B8FF"),
    "ciano":    ("#00E5FF", "#0099B3", "#A5F2FF"),
    "rosa":     ("#FF4DD8", "#D11FA8", "#FFB3F0"),
}
PASTEL = {
    "azul":     ("#A9C6FF", "#8AA8E8", "#D6E4FF"),
    "vermelho": ("#FFB3B8", "#F08A90", "#FFD9DC"),
    "amarelo":  ("#FFE08A", "#F2C14E", "#FFF0B8"),
    "verde":    ("#A8E6C5", "#7CCFA6", "#D2F5E3"),
    "laranja":  ("#FFC09A", "#F09A63", "#FFE0C2"),
    "roxo":     ("#CDB2FF", "#A98AE8", "#E4D6FF"),
    "ciano":    ("#A5E8F5", "#7ACFDE", "#D2F5FB"),
    "rosa":     ("#FFB8D9", "#F08AB8", "#FFD6E8"),
}
NEUTRALS_P1 = ["#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"]
NEUTRALS_NEON = ["#FFFFFF", "#E8ECF5", "#C9D2E3", "#8A97B1"]
LIGHT_TONES = set()
SHADOW_TONES = set()
for _fam, (_b, _s, _l) in FAMS_P1.items():
    LIGHT_TONES.add(_l)
    SHADOW_TONES.add(_s)

def color_map(target):
    """Retorna dict cor_P1 -> cor_alvo para os estilos 6/7/8/9/10."""
    m = {}
    if target == 6:
        fams, neut = FAMS_P1, NEUTRALS_P1
    elif target == 7:
        fams, neut = NEON, NEUTRALS_NEON
    elif target in (9, 10):
        fams, neut = FAMS_P1, NEUTRALS_P1
    else:
        fams, neut = PASTEL, NEUTRALS_P1
    for fam, (b, s, l) in FAMS_P1.items():
        tb, ts, tl = fams[fam]
        m[b], m[s], m[l] = tb, ts, tl
    for a, b in zip(NEUTRALS_P1, neut):
        m[a] = b
    m[OUTLINE] = "#FFFFFF" if target == 7 else OUTLINE
    return m

def tag(el):
    return el.tag.split("}")[-1]

def fnum(el, name, default=0.0):
    try:
        return float(el.get(name, default))
    except (TypeError, ValueError):
        return float(default)

# ------------------------------------------------------------------ path parsing
_NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
_TOK = re.compile(r"[MmLlHhVvAaQqCcTtSsZz]|" + _NUM)

def parse_path(d):
    """Retorna (pontos_achatados, fechado). Pontos incluem amostras de arcos/curvas."""
    toks = _TOK.findall(d or "")
    pts, closed = [], False
    cur, start = (0.0, 0.0), (0.0, 0.0)
    prev_q, prev_c = None, None  # últimos pontos de controle (para T/S)
    i, cmd = 0, None
    def num():
        nonlocal i
        if i >= len(toks):
            return 0.0
        v = float(toks[i]); i += 1
        return v
    def pt(x, y, rel):
        return (cur[0] + x, cur[1] + y) if rel else (x, y)
    while i < len(toks):
        t = toks[i]
        if re.match(r"[A-Za-z]", t):
            cmd = t; i += 1
            if cmd in "Zz":
                closed = True
                if pts and pts[-1] != start:
                    pts.append(start)
                cur = start
                continue
        if cmd is None:
            break
        rel = cmd.islower()
        c = cmd.upper()
        if c == "M":
            x, y = num(), num()
            cur = pt(x, y, rel); start = cur
            pts.append(cur)
            prev_q, prev_c = None, None
            cmd = "L" if not rel else "l"
        elif c == "L":
            x, y = num(), num()
            cur = pt(x, y, rel); pts.append(cur)
            prev_q, prev_c = None, None
        elif c == "H":
            x = num()
            cur = (cur[0] + x, cur[1]) if rel else (x, cur[1]); pts.append(cur)
            prev_q, prev_c = None, None
        elif c == "V":
            y = num()
            cur = (cur[0], cur[1] + y) if rel else (cur[0], y); pts.append(cur)
            prev_q, prev_c = None, None
        elif c == "Q":
            x1, y1, x, y = num(), num(), num(), num()
            p1 = pt(x1, y1, rel); p2 = pt(x, y, rel)
            prev_q = p1
            for k in range(1, 17):
                t_ = k / 16.0
                pts.append((
                    (1 - t_) ** 2 * cur[0] + 2 * (1 - t_) * t_ * p1[0] + t_ ** 2 * p2[0],
                    (1 - t_) ** 2 * cur[1] + 2 * (1 - t_) * t_ * p1[1] + t_ ** 2 * p2[1]))
            cur = p2
        elif c == "T":
            # quadrática suave: controle = reflexo do controle anterior
            x, y = num(), num()
            p2 = pt(x, y, rel)
            p1 = (2 * cur[0] - prev_q[0], 2 * cur[1] - prev_q[1]) if prev_q else cur
            prev_q = p1
            for k in range(1, 17):
                t_ = k / 16.0
                pts.append((
                    (1 - t_) ** 2 * cur[0] + 2 * (1 - t_) * t_ * p1[0] + t_ ** 2 * p2[0],
                    (1 - t_) ** 2 * cur[1] + 2 * (1 - t_) * t_ * p1[1] + t_ ** 2 * p2[1]))
            cur = p2
        elif c == "C":
            x1, y1, x2, y2, x, y = num(), num(), num(), num(), num(), num()
            p1, p2, p3 = pt(x1, y1, rel), pt(x2, y2, rel), pt(x, y, rel)
            prev_c = p2
            for k in range(1, 17):
                t_ = k / 16.0
                pts.append((
                    (1 - t_) ** 3 * cur[0] + 3 * (1 - t_) ** 2 * t_ * p1[0] + 3 * (1 - t_) * t_ ** 2 * p2[0] + t_ ** 3 * p3[0],
                    (1 - t_) ** 3 * cur[1] + 3 * (1 - t_) ** 2 * t_ * p1[1] + 3 * (1 - t_) * t_ ** 2 * p2[1] + t_ ** 3 * p3[1]))
            cur = p3
        elif c == "S":
            # cúbica suave: 1o controle = reflexo do 2o controle anterior
            x2, y2, x, y = num(), num(), num(), num()
            p1 = (2 * cur[0] - prev_c[0], 2 * cur[1] - prev_c[1]) if prev_c else cur
            p2, p3 = pt(x2, y2, rel), pt(x, y, rel)
            prev_c = p2
            for k in range(1, 17):
                t_ = k / 16.0
                pts.append((
                    (1 - t_) ** 3 * cur[0] + 3 * (1 - t_) ** 2 * t_ * p1[0] + 3 * (1 - t_) * t_ ** 2 * p2[0] + t_ ** 3 * p3[0],
                    (1 - t_) ** 3 * cur[1] + 3 * (1 - t_) ** 2 * t_ * p1[1] + 3 * (1 - t_) * t_ ** 2 * p2[1] + t_ ** 3 * p3[1]))
            cur = p3
        elif c == "A":
            rx, ry, rot, laf, sf, x, y = num(), num(), num(), num(), num(), num(), num()
            p2 = pt(x, y, rel)
            pts.extend(_arc_points(cur, p2, rx, ry, rot, int(laf), int(sf)))
            cur = p2
            prev_q, prev_c = None, None
        else:
            break
    return pts, closed

def _arc_points(p1, p2, rx, ry, rot_deg, laf, sf, n=24):
    if rx == 0 or ry == 0 or p1 == p2:
        return [p2]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(rot_deg % 360.0)
    dx, dy = (p1[0] - p2[0]) / 2.0, (p1[1] - p2[1]) / 2.0
    cos_p, sin_p = math.cos(phi), math.sin(phi)
    x1p = cos_p * dx + sin_p * dy
    y1p = -sin_p * dx + cos_p * dy
    lam = (x1p ** 2) / (rx ** 2) + (y1p ** 2) / (ry ** 2)
    if lam > 1:
        s = math.sqrt(lam); rx, ry = rx * s, ry * s
    num_ = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2
    den = rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2
    co = math.sqrt(max(0.0, num_ / den)) if den else 0.0
    if laf == sf:
        co = -co
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx
    cx = cos_p * cxp - sin_p * cyp + (p1[0] + p2[0]) / 2.0
    cy = sin_p * cxp + cos_p * cyp + (p1[1] + p2[1]) / 2.0
    def ang(ux, uy, vx, vy):
        d = (ux * vx + uy * vy) / (math.hypot(ux, uy) * math.hypot(vx, vy))
        a = math.degrees(math.acos(max(-1.0, min(1.0, d))))
        return -a if (ux * vy - uy * vx) < 0 else a
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry) % 360.0
    if not sf and dt > 0:
        dt -= 360.0
    if sf and dt < 0:
        dt += 360.0
    out = []
    for k in range(1, n + 1):
        a = math.radians(t1 + dt * k / n)
        out.append((cx + rx * math.cos(a) * cos_p - ry * math.sin(a) * sin_p,
                    cy + rx * math.cos(a) * sin_p + ry * math.sin(a) * cos_p))
    return out

def parse_points(s):
    vals = [float(v) for v in re.findall(_NUM, s or "")]
    return [(vals[i], vals[i + 1]) for i in range(0, len(vals) - 1, 2)]

def shape_points(el):
    """Pontos achatados da geometria do elemento (para bbox/assinatura)."""
    t = tag(el)
    if t == "path":
        pts, _ = parse_path(el.get("d", ""))
        return pts
    if t in ("polygon", "polyline"):
        return parse_points(el.get("points", ""))
    if t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in
                [2 * math.pi * k / 16 for k in range(16)]]
    if t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        rx, ry = fnum(el, "rx"), fnum(el, "ry")
        return [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in
                [2 * math.pi * k / 16 for k in range(16)]]
    if t == "rect":
        x, y = fnum(el, "x"), fnum(el, "y")
        w, h = fnum(el, "width"), fnum(el, "height")
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if t == "line":
        return [(fnum(el, "x1"), fnum(el, "y1")), (fnum(el, "x2"), fnum(el, "y2"))]
    return []

def bbox_of(el):
    pts = shape_points(el)
    if not pts:
        return (0, 0, 0, 0)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))

def fill_polygon(el):
    """Polígono shapely de um elemento preenchido (sempre válido)."""
    t = tag(el)
    p = None
    if t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        p = Polygon([(cx + r * math.cos(2 * math.pi * k / 40),
                      cy + r * math.sin(2 * math.pi * k / 40)) for k in range(40)])
    elif t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        rx, ry = fnum(el, "rx"), fnum(el, "ry")
        p = Polygon([(cx + rx * math.cos(2 * math.pi * k / 40),
                      cy + ry * math.sin(2 * math.pi * k / 40)) for k in range(40)])
    elif t == "rect":
        x, y = fnum(el, "x"), fnum(el, "y")
        w, h = fnum(el, "width"), fnum(el, "height")
        rx = min(fnum(el, "rx", 0.0), w / 2, h / 2)
        ry = min(fnum(el, "ry", rx), w / 2, h / 2)
        if rx <= 0:
            p = Polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
        else:
            pts = []
            for cx, cy, a0 in [(x + w - rx, y + ry, -90), (x + w - rx, y + h - ry, 0),
                               (x + rx, y + h - ry, 90), (x + rx, y + ry, 180)]:
                for k in range(5):
                    a = math.radians(a0 + 90 * k / 4)
                    pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
            p = Polygon(pts)
    elif t == "polygon":
        p = Polygon(parse_points(el.get("points", "")))
    elif t == "path":
        pts, _ = parse_path(el.get("d", ""))
        if len(pts) >= 3:
            p = Polygon(pts)
    return valid(p)

def stroke_linestring(el):
    """LineString achatada de um elemento com stroke (fill none)."""
    t = tag(el)
    if t == "line":
        return LineString([(fnum(el, "x1"), fnum(el, "y1")), (fnum(el, "x2"), fnum(el, "y2"))])
    if t == "polyline":
        pts = parse_points(el.get("points", ""))
        return LineString(pts) if len(pts) >= 2 else None
    if t == "polygon":
        pts = parse_points(el.get("points", ""))
        return LineString(pts + [pts[0]]) if len(pts) >= 2 else None
    if t == "path":
        pts, closed = parse_path(el.get("d", ""))
        if closed and pts and pts[0] != pts[-1]:
            pts = pts + [pts[0]]
        return LineString(pts) if len(pts) >= 2 else None
    if t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        pts = [(cx + r * math.cos(2 * math.pi * k / 40),
                cy + r * math.sin(2 * math.pi * k / 40)) for k in range(41)]
        return LineString(pts)
    if t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        rx, ry = fnum(el, "rx"), fnum(el, "ry")
        pts = [(cx + rx * math.cos(2 * math.pi * k / 40),
                cy + ry * math.sin(2 * math.pi * k / 40)) for k in range(41)]
        return LineString(pts)
    if t == "rect":
        poly = polygonal(fill_polygon(el))
        if not poly:
            return None
        biggest = max(_polys_of(poly), key=lambda p: p.area)
        return LineString(list(biggest.exterior.coords))
    return None

def geom_signature(el):
    pts = shape_points(el)
    sig = tuple((round(x, 1), round(y, 1)) for x, y in pts[:60])
    return (tag(el), sig)

def geom_key(el):
    """Assinatura completa (todos os pontos) — para desduplicar elementos
    idênticos sem confundir formas que só começam iguais."""
    pts = shape_points(el)
    return (tag(el), tuple((round(x, 1), round(y, 1)) for x, y in pts))

def ring_path(ring):
    coords = [(round(x, 1), round(y, 1)) for x, y in ring.coords]
    if len(coords) < 2:
        return ""
    d = f"M {coords[0][0]} {coords[0][1]}"
    for x, y in coords[1:-1]:
        d += f" L {x} {y}"
    return d + " Z"

def geom_to_path(geom):
    """MultiPolygon/Polygon -> d com subpaths (para fill-rule evenodd)."""
    parts = []
    for p in _polys_of(geom):
        if p.is_empty or p.area < 0.5:
            continue
        parts.append(ring_path(p.exterior))
        for hole in p.interiors:
            parts.append(ring_path(hole))
    return " ".join(p for p in parts if p)

# ------------------------------------------------------------------ auxiliares
SHAPES = {"path", "circle", "ellipse", "rect", "line", "polyline", "polygon"}

def iter_shapes(root):
    return [el for el in root.iter() if tag(el) in SHAPES]

def dominant_family(root):
    """Família mais frequente (tons base) nos fills/strokes do ícone."""
    counts = {}
    for el in iter_shapes(root):
        for attr in ("fill", "stroke"):
            c = (el.get(attr) or "").upper()
            for fam, (b, s, l) in FAMS_P1.items():
                if c in (b, s, l):
                    counts[fam] = counts.get(fam, 0) + 1
    if not counts:
        return None
    return max(counts.items(), key=lambda kv: kv[1])[0]

def group_strokes(items):
    """Agrupa itens de stroke por geometria; retorna representantes.
    items: lista de dicts {el, geom(LineString), sw, stroke}.
    Regra: grupo com membro branco -> fica o branco; grupo com #1B2433 +
    colorido -> fica o mais grosso; senão fica o mais grosso."""
    groups = {}
    for it in items:
        groups.setdefault(geom_signature(it["el"]), []).append(it)
    reps = []
    for sig, members in groups.items():
        strokes = [m["stroke"] for m in members]
        if WHITE in strokes:
            rep = [m for m in members if m["stroke"] == WHITE][0]
        else:
            rep = max(members, key=lambda m: m["sw"])
        reps.append(rep)
    return reps

def stroke_buffer(item):
    ls = stroke_linestring(item["el"])
    if ls is None or ls.is_empty:
        return None
    try:
        return valid(ls.buffer(item["sw"] / 2.0, cap_style=1, join_style=1, resolution=12))
    except Exception:
        return None

# ------------------------------------------------------------------ ESTILOS 2/3 (flat)
def star_ring_svg(name, mono):
    """star-empty nos estilos flat: ANEL de estrela (externa + interna
    como furo evenodd), nunca sólida — senão fica idêntica à cheia."""
    outer = star5_points(64, 64, 52, 22)
    inner = star5_points(64, 64, 36, 15)
    def d(pts):
        return f"M {pts[0][0]} {pts[0][1]} " + " ".join(f"L {x} {y}" for x, y in pts[1:]) + " Z"
    path = f"{spark_path(110, 18, 7)} {d(outer)} {d(inner)}"
    new = ET.Element("svg", {"xmlns": NS, "viewBox": "0 0 128 128"})
    ET.SubElement(new, "title").text = name
    ET.SubElement(new, "path", {"d": path, "fill": mono, "fill-rule": "evenodd"})
    return new

def convert_flat(root, name, mono):
    """Silhueta mono + furos. Retorna nova raiz <svg>."""
    if name == "star-empty":
        return star_ring_svg(name, mono)
    fills = []   # {el, poly}
    strokes = []  # {el, sw, stroke}
    for el in iter_shapes(root):
        fill = (el.get("fill") or "none").upper()
        stroke = (el.get("stroke") or "none").upper()
        sw = float(el.get("stroke-width", "6") or "6")
        # (star-empty é tratada pelo atalho star_ring_svg antes daqui.)
        if fill != "NONE":
            poly = fill_polygon(el)
            if poly is not None and not poly.is_empty and poly.area > 0.1:
                fills.append({"el": el, "poly": poly, "fill": fill})
        elif stroke != "NONE":
            strokes.append({"el": el, "sw": sw, "stroke": stroke})
    if not fills and not strokes:
        raise ValueError(f"{name}: sem geometria")
    # Desduplica fills idênticos (mesma geometria + cor): sem isso, duas
    # cópias iguais se classificam mutuamente como "furo" (covered_by) e a
    # forma some da silhueta — em 0.3.0 o flat de eye/terminal era só a
    # faísca. 16 fontes têm fills duplicados (eye, terminal, lemon...).
    _seen_fill, _fills = set(), []
    for f in fills:
        _k = (geom_key(f["el"]), f["fill"])
        if _k not in _seen_fill:
            _seen_fill.add(_k)
            _fills.append(f)
    fills = _fills
    # união de todos os fills (para classificação e contenção)
    all_fill_union = valid(unary_union([f["poly"] for f in fills])) if fills else None
    # furos: fills brancos contidos em outros fills
    hole_polys = []
    sil_polys = []
    for f in fills:
        # detalhes claros ou escuros (#1B2433: pontos, barras do boleto,
        # módulos do QR, cabelos, faixa do cartão) contidos em outros fills
        # viram furos — como silhueta, sumiam no preto.
        if f["fill"] in (WHITE, "#F2F5FA", OUTLINE) and all_fill_union is not None:
            others = [g["poly"] for g in fills if g is not f]
            if others:
                u = valid(unary_union(others))
                if f["poly"].covered_by(u):
                    hole_polys.append(f["poly"])
                    continue
        sil_polys.append(f["poly"])
    # strokes: representantes por geometria
    reps = group_strokes(strokes)
    base_union = all_fill_union
    for rep in reps:
        buf = stroke_buffer(rep)
        if buf is None or buf.is_empty:
            continue
        if base_union is not None and base_union.area > 0:
            inside = buf.intersection(base_union).area / buf.area if buf.area > 0 else 0.0
        else:
            inside = 0.0
        if inside >= 0.55:
            hole_polys.append(buf)
        elif inside <= 0.45:
            sil_polys.append(buf)
        # 0.45-0.55: traço de contorno/borda -> descartado
    # casos especiais: divider-* -> faixa sólida (sem furo da linha de luz)
    if name.startswith("divider-"):
        # refaz sem nenhum furo: só a união dos fills
        hole_polys = []
        sil_polys = [f["poly"] for f in fills]
    sil = valid(unary_union(sil_polys)) if sil_polys else None
    if sil is None or sil.is_empty:
        raise ValueError(f"{name}: silhueta vazia")
    if hole_polys:
        holes = valid(unary_union(hole_polys))
        sil = valid(sil.difference(holes))
    sil = valid(sil.simplify(0.6, preserve_topology=True))
    d = geom_to_path(sil)
    if not d:
        raise ValueError(f"{name}: path vazio após simplificação")
    new = ET.Element("svg", {"xmlns": NS, "viewBox": "0 0 128 128"})
    ET.SubElement(new, "title").text = name
    ET.SubElement(new, "path", {"d": d, "fill": mono, "fill-rule": "evenodd"})
    return new

# ------------------------------------------------------------------ ESTILOS 4/5 (outline)
def convert_outline(root, name, mono):
    """Só linhas, stroke-width 8 uniforme. Pontinhos (círculo r<=6) ficam cheios.
    Sombras (tons escuros/claros no pé da forma) são descartadas: como
    contorno, elas virariam linhas cortando o ícone ao meio."""
    new = ET.Element("svg", {"xmlns": NS, "viewBox": "0 0 128 128"})
    ET.SubElement(new, "title").text = name
    seen = set()
    is_linha = name in ("divider-left", "divider-middle", "divider-right")
    # sombras a descartar: fill em tom sombra/luz ou #C9D2E3, contido no bbox
    # de outra forma, na metade inferior e encostando no pé dela (não é faísca)
    _fills = [(el, bbox_of(el)) for el in iter_shapes(root)
              if (el.get("fill") or "none").upper() != "NONE"]
    _drop = set()
    for _el, _b in _fills:
        _c = (_el.get("fill") or "").upper()
        if _c not in SHADOW_TONES and _c not in LIGHT_TONES and _c != "#C9D2E3":
            continue
        if tag(_el) == "path" and "Q" in (_el.get("d") or "") and (_b[2] - _b[0]) <= 36:
            continue  # faísca, nunca descartar
        for _el2, _b2 in _fills:
            if _el2 is _el:
                continue
            if _b[0] >= _b2[0] and _b[1] >= _b2[1] and _b[2] <= _b2[2] and _b[3] <= _b2[3]:
                _cy = (_b2[1] + _b2[3]) / 2.0
                if _b[1] >= _cy - 8 and (_b2[3] - _b[3]) <= 10:
                    _drop.add(id(_el))
                break
    for el in iter_shapes(root):
        if id(el) in _drop:
            continue
        if name == "star" and tag(el) == "circle" and fnum(el, "r") == 7:
            continue  # ponto central: sai, entra a segunda estrela menor
        if name in ("star", "star-empty") and tag(el) == "polygon" \
                and len(shape_points(el)) == 3 \
                and (el.get("fill") or "").upper() in ("#FFE59A", WHITE):
            continue  # triângulo de luz na ponta: fora, estrela fica limpa
        t = tag(el)
        fill = (el.get("fill") or "none").upper()
        stroke = (el.get("stroke") or "none").upper()
        if is_linha:
            # só as duas linhas + ponta arredondada (paths/lines com fill none)
            if fill != "NONE":
                continue
            if stroke in LIGHT_TONES or stroke == "#F2F5FA":
                continue
        if fill != "NONE":
            if t == "circle" and fnum(el, "r") <= 6:
                a = {"cx": el.get("cx"), "cy": el.get("cy"), "r": el.get("r"), "fill": mono}
                key = (t, tuple(sorted(a.items())))
                if key not in seen:
                    seen.add(key)
                    ET.SubElement(new, "circle", a)
                continue
            # vira contorno
            a = dict(el.attrib)
            a["fill"] = "none"
            a["stroke"] = mono
            a["stroke-width"] = "8"
            a["stroke-linecap"] = "round"
            a["stroke-linejoin"] = "round"
            key = (t, tuple(sorted((k, v) for k, v in a.items())))
            if key in seen:
                continue
            seen.add(key)
            ET.SubElement(new, t, a)
        else:
            if stroke in LIGHT_TONES or stroke == "#F2F5FA":
                continue  # linha de luz: descartada
            if stroke == "NONE":
                continue
            a = dict(el.attrib)
            a["fill"] = "none"
            a["stroke"] = mono
            a["stroke-width"] = "8"
            a["stroke-linecap"] = "round"
            a["stroke-linejoin"] = "round"
            key = (t, tuple(sorted((k, v) for k, v in a.items())))
            if key in seen:
                continue
            seen.add(key)
            ET.SubElement(new, t, a)
    if name == "star":
        # segunda estrela menor concêntrica; o ponto central some
        d, _ = star5_path(64, 64, 26, 12)
        ET.SubElement(new, "path", {"d": d, "fill": "none", "stroke": mono,
                                    "stroke-width": "8", "stroke-linecap": "round",
                                    "stroke-linejoin": "round"})
    return new

# ------------------------------------------------------------------ PACOTES 6/7/8 (recolor)
def convert_recolor(root, name, target, keep_underlay=False):
    """Recolore por família/papel. Estilo 6: sem contorno (remove overlays
    de contorno e recolore detalhes para o tom escuro da família dominante).
    keep_underlay=True (estilos 1, 7, 8, 9, 10): num grupo de traços com a
    mesma geometria, o membro #1B2433 (underlay do traço duplo) é MANTIDO
    junto com o membro colorido — a derivação antiga o descartava e os
    X/setas/arcos ficavam sem contorno."""
    cmap = color_map(target)
    new_root = ET.fromstring(ET.tostring(root))
    fam = dominant_family(new_root)
    dark = FAMS_P1[fam][1] if fam else None
    # 1) agrupa strokes por geometria e resolve duplos.
    stroke_items = []
    for el in iter_shapes(new_root):
        if (el.get("fill") or "none").upper() == "NONE" and (el.get("stroke") or "none").upper() != "NONE":
            stroke_items.append({"el": el, "sw": float(el.get("stroke-width", "6") or "6"),
                                 "stroke": (el.get("stroke") or "").upper()})
    _groups = {}
    for it in stroke_items:
        _groups.setdefault(geom_signature(it["el"]), []).append(it)
    _reps = set()
    for _sig, _members in _groups.items():
        _non = [m for m in _members if m["stroke"] != OUTLINE]
        _rep = max(_non, key=lambda m: m["sw"]) if _non else max(_members, key=lambda m: m["sw"])
        _reps.add(id(_rep["el"]))
        if keep_underlay:
            for m in _members:
                if m["stroke"] == OUTLINE:
                    _reps.add(id(m["el"]))
    drop = {id(it["el"]) for it in stroke_items if id(it["el"]) not in _reps}
    # 2) união dos fills (para classificar traços de contorno no pacote 6)
    fill_polys = []
    for el in iter_shapes(new_root):
        if (el.get("fill") or "none").upper() != "NONE":
            p = fill_polygon(el)
            if p is not None and not p.is_empty:
                fill_polys.append(p)
    base_union = valid(unary_union(fill_polys)) if fill_polys else None
    for el in list(iter_shapes(new_root)):
        if id(el) in drop:
            new_root.remove(el)  # shapes são filhos diretos da raiz
            continue
        fill = (el.get("fill") or "none").upper()
        stroke = (el.get("stroke") or "none").upper()
        sw = float(el.get("stroke-width", "6") or "6")
        if target == 6:
            if fill != "NONE":
                # preenchimento claro demais e grande -> cinza médio (visível no claro)
                if fill in (WHITE, "#F2F5FA"):
                    x0, y0, x1, y1 = bbox_of(el)
                    if (x1 - x0) >= 24 or (y1 - y0) >= 24:
                        el.set("fill", "#C9D2E3")
                # remove contorno de formas preenchidas
                if stroke == OUTLINE:
                    el.attrib.pop("stroke", None)
                    el.attrib.pop("stroke-width", None)
                elif stroke != "NONE" and stroke in cmap:
                    el.set("stroke", cmap[stroke])
            else:
                # só traço
                if stroke == OUTLINE:
                    if sw >= 6:
                        buf = stroke_buffer({"el": el, "sw": sw, "stroke": stroke})
                        if buf is not None and base_union is not None and buf.area > 0:
                            inside = buf.intersection(base_union).area / buf.area
                        else:
                            inside = 0.0
                        if 0.35 < inside < 0.65:
                            try:
                                new_root.remove(el)
                            except ValueError:
                                pass
                            continue
                        el.set("stroke", dark if dark else "#8A97B1")
                    else:
                        el.set("stroke", dark if dark else "#8A97B1")
                elif stroke in cmap:
                    el.set("stroke", cmap[stroke])
        else:
            if fill != "NONE" and fill in cmap:
                # Neon: detalhes escuros (#1B2433) viram azul-escuro neon —
                # branco sumiria sobre os documentos claros (boleto, QR).
                el.set("fill", "#0077FF" if (target == 7 and fill == OUTLINE) else cmap[fill])
            if stroke != "NONE" and stroke in cmap:
                el.set("stroke", cmap[stroke])
    return new_root

# ------------------------------------------------------------------ ESTILO 9 (duotone)
def convert_duotone(root, name):
    """Só dois tons por ícone: claro + escuro da família dominante.
    Contorno #1B2433 sw6 mantido; faixa de luz e faísca removidas;
    underlay dos traços duplos preservado. star-empty vira só contorno."""
    if name == "star-empty":
        new = ET.Element("svg", {"xmlns": NS, "viewBox": "0 0 128 128"})
        ET.SubElement(new, "title").text = name
        d, _ = star5_path(64, 64, 52, 22)
        ET.SubElement(new, "path", {"d": d, "fill": "none", "stroke": OUTLINE,
                                    "stroke-width": "6", "stroke-linecap": "round",
                                    "stroke-linejoin": "round"})
        return new
    new_root = ET.fromstring(ET.tostring(root))
    fam = dominant_family(new_root)
    if fam:
        light, dark = FAMS_P1[fam][2], FAMS_P1[fam][1]
    else:
        light, dark = "#F2F5FA", "#8A97B1"
    base_tones = {b for _, (b, _, _) in FAMS_P1.items()}
    shadow_tones = {s for _, (_, s, _) in FAMS_P1.items()}
    # grupos de traços: mantém o underlay #1B2433 junto com o colorido
    stroke_items = []
    for el in iter_shapes(new_root):
        if (el.get("fill") or "none").upper() == "NONE" and (el.get("stroke") or "none").upper() != "NONE":
            stroke_items.append({"el": el, "sw": float(el.get("stroke-width", "6") or "6"),
                                 "stroke": (el.get("stroke") or "").upper()})
    _groups = {}
    for it in stroke_items:
        _groups.setdefault(geom_signature(it["el"]), []).append(it)
    _reps = set()
    for _sig, _members in _groups.items():
        _non = [m for m in _members if m["stroke"] != OUTLINE]
        _rep = max(_non, key=lambda m: m["sw"]) if _non else max(_members, key=lambda m: m["sw"])
        _reps.add(id(_rep["el"]))
        for m in _members:
            if m["stroke"] == OUTLINE:
                _reps.add(id(m["el"]))
    drop = {id(it["el"]) for it in stroke_items if id(it["el"]) not in _reps}
    # fills claros/brancos cobertos por outros fills são símbolos -> escuros
    fill_polys = {}
    for el in iter_shapes(new_root):
        if (el.get("fill") or "none").upper() != "NONE":
            p = fill_polygon(el)
            if p is not None and not p.is_empty:
                fill_polys[id(el)] = p
    all_pols = list(fill_polys.values())
    for el in list(iter_shapes(new_root)):
        if id(el) in drop:
            new_root.remove(el)
            continue
        fill = (el.get("fill") or "none").upper()
        stroke = (el.get("stroke") or "none").upper()
        sw = float(el.get("stroke-width", "6") or "6")
        # faísca: path com curvas Q, fill amarelo-claro, bbox pequena
        if tag(el) == "path" and fill == "#FFE59A" and "Q" in (el.get("d") or ""):
            x0, y0, x1, y1 = bbox_of(el)
            if (x1 - x0) <= 36 and (y1 - y0) <= 36:
                new_root.remove(el)
                continue
        # faixa de luz: traço em tom claro
        if stroke in LIGHT_TONES:
            new_root.remove(el)
            continue
        if fill != "NONE":
            if fill in base_tones:
                el.set("fill", light)
            elif fill in shadow_tones or fill in (OUTLINE, "#8A97B1"):
                el.set("fill", dark)
            elif fill in LIGHT_TONES:
                el.set("fill", light)
            elif fill in (WHITE, "#F2F5FA", "#C9D2E3"):
                p = fill_polys.get(id(el))
                covered = False
                if p is not None:
                    others = [q for k, q in fill_polys.items() if k != id(el)]
                    if others:
                        u = valid(unary_union(others))
                        covered = bool(p.covered_by(u))
                el.set("fill", dark if covered else light)
        if stroke != "NONE":
            if stroke == OUTLINE:
                if sw <= 4:
                    el.set("stroke", dark)
            elif stroke == WHITE or stroke in base_tones or stroke in shadow_tones \
                    or stroke in LIGHT_TONES or stroke in ("#C9D2E3", "#8A97B1"):
                el.set("stroke", dark)
    return new_root

# ------------------------------------------------------------------ ESTILO 10 (gradient)
def convert_gradient(root, name):
    """Preenchimentos base com gradiente linear (claro -> base da família)
    em <defs>; sombras planas em tom escuro; contorno #1B2433 sw6;
    símbolos brancos; underlay dos traços duplos preservado."""
    new_root = convert_recolor(root, name, 10, keep_underlay=True)
    base_tones = {}
    for fam, (b, s, l) in FAMS_P1.items():
        base_tones[b] = (fam, l)
    used = {}
    for el in iter_shapes(new_root):
        fill = (el.get("fill") or "none").upper()
        if fill in base_tones:
            fam, light = base_tones[fill]
            used[fam] = light
            el.set("fill", f"url(#g-{fam})")
        # traços em tom base viram tom escuro da família (o tom base só
        # existe dentro do gradiente; como traço plano, sumiria no fill)
        stroke = (el.get("stroke") or "none").upper()
        if stroke in base_tones:
            fam = base_tones[stroke][0]
            el.set("stroke", FAMS_P1[fam][1])
    if used:
        defs = ET.Element("defs")
        for fam in sorted(used):
            light = used[fam]
            base = FAMS_P1[fam][0]
            grad = ET.SubElement(defs, "linearGradient",
                                 {"id": f"g-{fam}", "x1": "0", "y1": "0",
                                  "x2": "0", "y2": "1"})
            ET.SubElement(grad, "stop", {"offset": "0", "stop-color": light})
            ET.SubElement(grad, "stop", {"offset": "1", "stop-color": base})
        new_root.insert(1, defs)
    return new_root

# ------------------------------------------------------------------ saída
def write_svg(root, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(ET.tostring(root, encoding="unicode"))

def render_png(svg_path, png_path):
    import cairosvg
    with open(svg_path, "rb") as f:
        data = f.read()
    cairosvg.svg2png(bytestring=data, output_width=128, output_height=128,
                     write_to=png_path)

TEST_NAMES = ["check-circle", "star", "shopping-cart", "lock", "hammer"]

def parse_args(argv):
    styles, icons, test = [], [], False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--test":
            test = True
        elif a == "--styles":
            i += 1
            while i < len(argv) and not argv[i].startswith("--"):
                styles.append(argv[i]); i += 1
            continue
        elif a == "--icons":
            i += 1
            while i < len(argv) and not argv[i].startswith("--"):
                icons.append(argv[i]); i += 1
            continue
        i += 1
    return styles, icons, test

def style_num(s):
    if s in SLUG_TO_NUM:
        return SLUG_TO_NUM[s]
    return int(s)

def convert(root, name, target):
    mono = {2: "#000000", 3: "#FFFFFF", 4: "#000000", 5: "#FFFFFF"}.get(target)
    if target == 1:
        return ET.fromstring(ET.tostring(root))  # fonte já é Lineal Color
    if target in (2, 3):
        return convert_flat(root, name, mono)
    if target in (4, 5):
        return convert_outline(root, name, mono)
    if target == 6:
        return convert_recolor(root, name, 6, keep_underlay=False)
    if target in (7, 8):
        return convert_recolor(root, name, target, keep_underlay=True)
    if target == 9:
        return convert_duotone(root, name)
    if target == 10:
        return convert_gradient(root, name)
    raise ValueError(f"estilo desconhecido: {target}")

def main():
    styles, icons, test = parse_args(sys.argv[1:])
    targets = [style_num(s) for s in styles] or sorted(STYLES)
    if test:
        icons = TEST_NAMES
    # TODOS os SVGs-fonte de source/svg/<categoria>/ (2436 conceitos).
    # Lista de (nome, categoria, caminho-fonte); --icons filtra por nome.
    all_src = []
    for dirpath, _dirs, files in os.walk(SRC):
        rel = os.path.relpath(dirpath, SRC)
        cat = "" if rel == "." else rel.split(os.sep)[0]
        for f in sorted(files):
            if f.endswith(".svg"):
                all_src.append((f[:-4], cat, os.path.join(dirpath, f)))
    all_src.sort()
    if icons:
        wanted = set(icons)
        names = [t for t in all_src if t[0] in wanted]
        missing = wanted - {t[0] for t in names}
        for m in sorted(missing):
            print(f"  AVISO ícone não encontrado: {m}")
    else:
        names = all_src
    for target in targets:
        slug = STYLES[target]
        out_svg = os.path.join(STYLES_DIR, slug, "svg")
        out_png = os.path.join(STYLES_DIR, slug, "png")
        os.makedirs(out_svg, exist_ok=True)
        os.makedirs(out_png, exist_ok=True)
        ok, fail = 0, []
        for name, cat, src_path in names:
            try:
                root = ET.parse(src_path).getroot()
                new = convert(root, name, target)
                svg_dir = os.path.join(out_svg, cat) if cat else out_svg
                png_dir = os.path.join(out_png, cat) if cat else out_png
                os.makedirs(svg_dir, exist_ok=True)
                os.makedirs(png_dir, exist_ok=True)
                sp = os.path.join(svg_dir, name + ".svg")
                write_svg(new, sp)
                render_png(sp, os.path.join(png_dir, name + ".png"))
                ok += 1
            except Exception as ex:
                fail.append((name, repr(ex)))
        print(f"estilo {target} ({slug}): {ok} gerados, {len(fail)} falhas")
        for n, e in fail:
            print(f"  FALHA {n}: {e}")

if __name__ == "__main__":
    main()
