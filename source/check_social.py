#!/usr/bin/env python3
"""Validador próprio dos 50 ícones sociais (Expansão 2): parse XML, viewBox,
tags permitidas, atributos proibidos, cores só da paleta do kit, tamanho
<= 8 KB, todo <line> com fill="none", 1 faísca por ícone, coordenadas
dentro do viewBox e bbox renderizada (via cairosvg) dentro de 8..120 com
lado maior >= 88."""
import io, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
NAMES = ["like-heart", "dislike", "share", "share-arrow", "share-nodes",
         "follow", "follow-plus", "unfollow", "subscribe", "subscribe-bell",
         "comment", "comment-bubble", "comment-dots", "reply", "reply-all",
         "forward", "forward-arrow", "mention", "mention-at", "tag-social",
         "trending", "trending-up", "viral", "fire-trend", "story",
         "story-ring", "reel", "post", "post-add", "feed", "feed-grid",
         "dm", "dm-open", "inbox-zero", "outbox", "send-plane",
         "send-message", "message-check", "message-read", "message-unread",
         "chat-group", "chat-video", "chat-voice", "voice-message",
         "voice-note", "call", "call-incoming", "call-outgoing",
         "call-missed", "call-end"]
# outbox colidiu com a leva de escritório: o arquivo desta leva é -social.
FILES = {n: (n + "-social" if n == "outbox" else n) for n in NAMES}

PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}
BAD_WORDS = ["<style", "<defs", "<use", "gradient", "opacity", "<text",
             "font"]
COORD_ATTRS = ("cx", "cy", "r", "x", "y", "width", "height", "x1", "y1",
               "x2", "y2", "points", "d")

errs, warns = [], []
try:
    import cairosvg
    from PIL import Image
    HAVE_RENDER = True
except Exception:
    HAVE_RENDER = False
    warns.append("sem cairosvg/PIL: bbox renderizada não verificada")

for n in NAMES:
    fn = FILES[n]
    p = os.path.join(BASE, "svg", fn + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando ({fn}.svg)")
        continue
    raw = open(p, "rb").read()
    if len(raw) > 8192:
        errs.append(f"{n}: SVG grande ({len(raw)} bytes)")
    text = raw.decode("utf-8")
    for w in BAD_WORDS:
        if w in text:
            errs.append(f"{n}: conteúdo proibido: {w!r}")
    if text.count("#FFE59A") < 1:
        errs.append(f"{n}: nenhuma faísca #FFE59A")
    try:
        root = ET.parse(p).getroot()
    except Exception as e:
        errs.append(f"{n}: XML inválido: {e}")
        continue
    if root.tag.split("}")[-1] != "svg" or \
            root.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox inválido")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append(f"{n}: tem width/height")
    sparks = 0
    title = None
    for el in root.iter():
        if el.tag.split("}")[-1] == "title":
            title = el
            break
    if title is None or title.text != n:
        errs.append(f"{n}: <title> ausente ou diferente do nome")
    for el in root.iter():
        t = el.tag.split("}")[-1]
        if t not in OK_TAGS:
            errs.append(f"{n}: tag proibida <{t}>")
        if (el.get("fill") or "").strip().upper() == "#FFE59A":
            sparks += 1
        for a in el.attrib:
            if a in BAD_ATTRS or "href" in a or a == "style":
                errs.append(f"{n}: atributo proibido {a}")
        if t == "line" and el.get("fill") != "none":
            errs.append(f"{n}: <line> sem fill=\"none\"")
        for k in ("fill", "stroke"):
            c = (el.get(k) or "").strip().upper()
            if c in ("", "NONE", "TRANSPARENT"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c):
                errs.append(f"{n}: cor inválida em {k}: {c}")
            elif c not in PALETTE:
                errs.append(f"{n}: cor fora da paleta ({k}): {c}")
        for a in COORD_ATTRS:
            v = el.get(a)
            if v is None:
                continue
            for num in re.findall(r"-?\d+(?:\.\d+)?", v):
                f = float(num)
                if f < -1 or f > 129:
                    errs.append(f"{n}: coordenada fora do viewBox: {a}={num}")
                    break
    if sparks != 1:
        errs.append(f"{n}: faíscas (fill #FFE59A) = {sparks} (esperado 1)")
    if HAVE_RENDER:
        img = Image.open(io.BytesIO(
            cairosvg.svg2png(bytestring=raw, output_width=128,
                             output_height=128))).convert("RGBA")
        bbox = img.getbbox()
        if bbox is None:
            errs.append(f"{n}: render vazio")
        else:
            x0, y0, x1, y1 = [v / 128 * 128 for v in bbox]
            w, h = x1 - x0, y1 - y0
            # geometria deve ficar em 8..120; o traço (sw 6) soma até 3 px
            if x0 < 5 or y0 < 5 or x1 > 123 or y1 > 123:
                errs.append(f"{n}: bbox renderizada fora de 8..120: "
                            f"({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})")
            if max(w, h) < 88:
                warns.append(f"{n}: objeto pequeno: {w:.0f}x{h:.0f} "
                             f"em ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})")

print(f"social: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | "
      f"{len(warns)} aviso(s)")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
