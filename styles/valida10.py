#!/usr/bin/env python3
"""Validador da Iconoteca — 10 estilos.
Uso: python3 valida10.py ESTILO PASTA [--sem-png] [--test]
ESTILO = 1..10 ou slug (lineal-color, flat-black, flat-white, outline-black,
outline-white, flat-color, neon, pastel, duotone, gradient).
PASTA = pasta do estilo (styles/<slug>), com svg/<categoria>/NOME.svg e
png/<categoria>/NOME.png. --test valida só os arquivos presentes
(sem erro de "SVG faltando"). Checa também o conteúdo desenhado em
2..126 (incluindo meia-largura do traço), exceto as 5 exceções de
source/TIGHTEN.md (divider-left/middle/right, eclipse, milky-way), que
podem tocar a borda por desenho. Sai com código 1 se houver ERRO."""
import sys, os, re, struct
import xml.etree.ElementTree as ET

# Catálogo = todos os SVGs-fonte de source/svg/<categoria>/ (2436 conceitos)
_SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "source", "svg")
CAT_OF = {}
if os.path.isdir(_SRC_DIR):
    for _dp, _ds, _fs in os.walk(_SRC_DIR):
        _rel = os.path.relpath(_dp, _SRC_DIR)
        _cat = "" if _rel == "." else _rel.split(os.sep)[0]
        for _f in _fs:
            if _f.endswith(".svg"):
                CAT_OF[_f[:-4]] = _cat
KEYS = sorted(CAT_OF)

# Exceções do aperto (source/TIGHTEN.md): o desenho É a margem — sem
# checagem de bbox de conteúdo.
BBOX_EXCEPTIONS = {"divider-left", "divider-middle", "divider-right",
                   "eclipse", "milky-way"}

STYLES = {1: "lineal-color", 2: "flat-black", 3: "flat-white",
          4: "outline-black", 5: "outline-white", 6: "flat-color",
          7: "neon", 8: "pastel", 9: "duotone", 10: "gradient"}
SLUG_TO_NUM = {v: k for k, v in STYLES.items()}

FAMS = {'azul': ('5B7CFA', '3F5BD6', 'BBCBFF'), 'vermelho': ('F25C66', 'CC3A47', 'FFB3B8'),
        'amarelo': ('FFC53D', 'E6A010', 'FFE59A'), 'verde': ('35C98A', '1F9E69', 'A6F0CC'),
        'laranja': ('FF8A3D', 'DB6A1F', 'FFC9A3'), 'roxo': ('9B6BFF', '7447D6', 'D6C2FF'),
        'ciano': ('2BC4E0', '1799B3', 'A5EBF7'), 'rosa': ('FF74B1', 'D9508E', 'FFC2DD')}
P1 = {'#1B2433', '#FFFFFF', '#F2F5FA', '#C9D2E3', '#8A97B1'} | {'#' + c for t in FAMS.values() for c in t}
NEON_FAMS = {'azul': ('00C2FF', '0077FF', '9BE8FF'), 'vermelho': ('FF3B5C', 'C40E2E', 'FF9AA8'),
             'amarelo': ('FFD60A', 'CC9A00', 'FFF3A0'), 'verde': ('00E676', '00A651', 'A5FFC9'),
             'laranja': ('FF6D00', 'DB4A00', 'FFB27A'), 'roxo': ('B967FF', '7B2FE0', 'D9B8FF'),
             'ciano': ('00E5FF', '0099B3', 'A5F2FF'), 'rosa': ('FF4DD8', 'D11FA8', 'FFB3F0')}
PASTEL_FAMS = {'azul': ('A9C6FF', '8AA8E8', 'D6E4FF'), 'vermelho': ('FFB3B8', 'F08A90', 'FFD9DC'),
               'amarelo': ('FFE08A', 'F2C14E', 'FFF0B8'), 'verde': ('A8E6C5', '7CCFA6', 'D2F5E3'),
               'laranja': ('FFC09A', 'F09A63', 'FFE0C2'), 'roxo': ('CDB2FF', 'A98AE8', 'E4D6FF'),
               'ciano': ('A5E8F5', '7ACFDE', 'D2F5FB'), 'rosa': ('FFB8D9', 'F08AB8', 'FFD6E8')}
NEON = {'#FFFFFF', '#E8ECF5', '#C9D2E3', '#8A97B1'} | {'#' + c for t in NEON_FAMS.values() for c in t}
PASTEL = {'#1B2433', '#FFFFFF', '#F2F5FA', '#C9D2E3', '#8A97B1'} | {'#' + c for t in PASTEL_FAMS.values() for c in t}
BASE_TONES = {'#' + t[0] for t in FAMS.values()}
LIGHT_TONES = {'#' + t[2] for t in FAMS.values()}
DARK_TONES = {'#' + t[1] for t in FAMS.values()}
DUOTONE = LIGHT_TONES | DARK_TONES | {'#1B2433', '#F2F5FA', '#8A97B1'}
GRADIENT = (P1 - BASE_TONES) | {'#FFFFFF'}
MONO = {2: '#000000', 3: '#FFFFFF', 4: '#000000', 5: '#FFFFFF'}
PALETTES = {1: P1, 6: P1, 7: NEON, 8: PASTEL, 9: DUOTONE, 10: GRADIENT}

def style_num(s):
    return SLUG_TO_NUM[s] if s in SLUG_TO_NUM else int(s)

PACK = style_num(sys.argv[1])
DIR = sys.argv[2]
NO_PNG = '--sem-png' in sys.argv
TEST = '--test' in sys.argv

# Resolve a pasta do estilo: styles/<slug>/ tem svg/ e png/ (por categoria);
# aceita também a pasta svg/ diretamente ou o layout plano legado.
if os.path.isdir(os.path.join(DIR, "svg")):
    SVG_DIR, PNG_DIR = os.path.join(DIR, "svg"), os.path.join(DIR, "png")
elif os.path.basename(os.path.normpath(DIR)) == "svg":
    SVG_DIR = DIR
    PNG_DIR = os.path.join(os.path.dirname(os.path.normpath(DIR)), "png")
else:
    SVG_DIR, PNG_DIR = DIR, DIR

def cat_path(base, key, ext):
    cat = CAT_OF.get(key, "")
    return os.path.join(base, cat, key + ext) if cat else os.path.join(base, key + ext)

# BBox de conteúdo (geometria achatada + meia-largura do traço), via o
# parser do motor. Tolerância de 0,5 px: o achatamento amostra as curvas.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as _eng

def content_bbox(root):
    x0, y0, x1, y1 = None, None, None, None
    for el in root.iter():
        if _eng.tag(el) not in _eng.SHAPES:
            continue
        pts = _eng.shape_points(el)
        if not pts:
            continue
        sw = 0.0
        if (el.get("stroke") or "none").lower() != "none":
            try:
                sw = float(el.get("stroke-width", "6") or "6")
            except ValueError:
                sw = 6.0
        e = sw / 2.0
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        lo_x, lo_y = min(xs) - e, min(ys) - e
        hi_x, hi_y = max(xs) + e, max(ys) + e
        x0 = lo_x if x0 is None else min(x0, lo_x)
        y0 = lo_y if y0 is None else min(y0, lo_y)
        x1 = hi_x if x1 is None else max(x1, hi_x)
        y1 = hi_y if y1 is None else max(y1, hi_y)
    if x0 is None:
        return None
    return (x0, y0, x1, y1)

OK_TAGS = {'svg', 'g', 'path', 'circle', 'ellipse', 'rect', 'line', 'polyline',
           'polygon', 'title', 'desc'}
if PACK == 10:
    OK_TAGS |= {'defs', 'linearGradient', 'stop'}
SHAPES = {'path', 'circle', 'ellipse', 'rect', 'line', 'polyline', 'polygon'}
errs, warns = [], []
def E(k, m): errs.append(f'ERRO  {k}: {m}')
def W(k, m): warns.append(f'AVISO {k}: {m}')
def tag(e): return e.tag.split('}')[-1]
def norm(c):
    c = (c or '').strip()
    return c.upper() if c.startswith('#') else c.lower()

def props(el):
    d = {k: v for k, v in el.attrib.items() if k in ('fill', 'stroke')}
    for part in el.attrib.get('style', '').split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            if k.strip() in ('fill', 'stroke'):
                d[k.strip()] = v.strip()
    return d

def walk(el, key, inh, grad_ids):
    t = tag(el)
    if t not in OK_TAGS:
        E(key, f'tag proibida <{t}>')
    for a in el.attrib:
        if 'href' in a or a in ('filter', 'mask', 'clip-path', 'opacity',
                               'fill-opacity', 'stroke-opacity'):
            E(key, f'atributo proibido {a}')
    if t == 'stop':
        sc = norm(el.attrib.get('stop-color', ''))
        if not re.fullmatch(r'#[0-9A-F]{6}', sc or ''):
            E(key, f'stop-color inválida: {sc}')
        elif sc not in P1:
            E(key, f'stop-color fora da paleta: {sc}')
    cur = dict(inh)
    cur.update({k: norm(v) for k, v in props(el).items()})
    if t in SHAPES:
        fill, stroke = cur.get('fill', '#000000'), cur.get('stroke', 'none')
        for kind, c in (('fill', fill), ('stroke', stroke)):
            if c in ('none', 'transparent'):
                continue
            if PACK == 10 and c.startswith('url(#'):
                m = re.fullmatch(r'url\(#(g-[a-z]+)\)', c)
                if not m or m.group(1) not in grad_ids:
                    E(key, f'gradiente inválido em {kind}: {c}')
                continue
            if not re.fullmatch(r'#[0-9A-F]{6}', c):
                E(key, f'cor inválida/abreviada em {kind}: {c}')
                continue
            if PACK in PALETTES and c not in PALETTES[PACK]:
                E(key, f'cor fora da paleta ({kind}): {c}')
            if PACK in MONO and c != MONO[PACK]:
                E(key, f'estilo {PACK} só aceita {MONO[PACK]} ({kind}: {c})')
        if PACK in (4, 5) and fill not in ('none', 'transparent') and not (
                t == 'circle' and float(el.attrib.get('r', 99)) <= 6):
            W(key, 'área preenchida em estilo outline (só pontos r<=6)')
        if PACK in (2, 3) and stroke not in ('none', 'transparent'):
            W(key, 'traço em estilo flat (prefira silhueta preenchida)')
        if PACK == 6 and stroke == '#1B2433':
            E(key, 'estilo 6 não aceita traço de contorno #1B2433')
    for ch in el:
        walk(ch, key, cur, grad_ids)

seen = set()
for _dp, _ds, _fs in os.walk(SVG_DIR):
    for f in _fs:
        b, ext = os.path.splitext(f)
        if ext in ('.svg', '.png'):
            seen.add(b)
            if b not in KEYS:
                E(b, 'arquivo com nome fora do catálogo')
for k in KEYS:
    p = cat_path(SVG_DIR, k, '.svg')
    if not os.path.exists(p):
        if not TEST:
            E(k, 'SVG faltando')
        continue
    if os.path.getsize(p) > 8192:
        E(k, f'SVG grande ({os.path.getsize(p)} bytes, máx 8192)')
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        E(k, f'XML inválido: {ex}')
        continue
    if tag(root) != 'svg':
        E(k, 'raiz não é <svg>')
        continue
    if root.attrib.get('viewBox', '').split() != ['0', '0', '128', '128']:
        E(k, 'viewBox deve ser "0 0 128 128"')
    for dim in ('width', 'height'):
        if dim in root.attrib and root.attrib[dim].replace('px', '') != '128':
            E(k, f'{dim} deve ser 128')
    grad_ids = set()
    if PACK == 10:
        for el in root.iter():
            if tag(el) == 'linearGradient':
                gid = el.attrib.get('id', '')
                grad_ids.add(gid)
                stops = [c for c in el if tag(c) == 'stop']
                if len(stops) < 2:
                    E(k, f'gradiente {gid} com menos de 2 stops')
    walk(root, k, {}, grad_ids)
    # conteúdo desenhado em 2..126 (tolerância 0,5 px p/ achatamento de curva)
    if k not in BBOX_EXCEPTIONS:
        bb = content_bbox(root)
        if bb is not None and (bb[0] < 1.5 or bb[1] < 1.5 or bb[2] > 126.5 or bb[3] > 126.5):
            E(k, f'conteúdo fora de 2..126: bbox '
                 f'{bb[0]:.1f}..{bb[2]:.1f} x {bb[1]:.1f}..{bb[3]:.1f}')
    if not NO_PNG:
        q = cat_path(PNG_DIR, k, '.png')
        if not os.path.exists(q):
            E(k, 'PNG faltando')
            continue
        d = open(q, 'rb').read()
        if d[:8] != b'\x89PNG\r\n\x1a\n':
            E(k, 'PNG inválido')
            continue
        w, h, bd, ct = struct.unpack('>IIBB', d[16:26])
        if (w, h) != (128, 128):
            E(k, f'PNG {w}x{h}, deve ser 128x128')
        if len(d) > 262144:
            E(k, f'PNG {len(d)} bytes (máx 262144)')
        if ct not in (4, 6) and b'tRNS' not in d:
            E(k, 'PNG sem transparência')
done = [k for k in KEYS if os.path.exists(cat_path(SVG_DIR, k, '.svg'))]
print(f'Estilo {PACK} ({STYLES[PACK]}): {len(done)}/{len(KEYS)} SVG encontrados | '
      f'{len(errs)} erro(s) | {len(warns)} aviso(s)')
for line in errs[:80] + warns[:40]:
    print(line)
sys.exit(1 if errs else 0)
