#!/usr/bin/env python3
"""Iconoteca — metadados do build 0.4.0.
Gera icons.json (2436 conceitos x 10 estilos), catalogo.json e atualiza
README.md e CHANGELOG.md. Roda DEPOIS do build dos estilos.
Categorias = subpastas de source/svg/ (autoridade: catalogo.json)."""
import ast, json, os

BASE = os.path.expanduser("~/workspace/iconoteca")
SRC = os.path.join(BASE, "source")
STYLES = ["lineal-color", "flat-black", "flat-white", "outline-black",
          "outline-white", "flat-color", "neon", "pastel", "duotone", "gradient"]
import ast, json, os

BASE = os.path.expanduser("~/workspace/iconoteca")
SRC = os.path.join(BASE, "source")
STYLES = ["lineal-color", "flat-black", "flat-white", "outline-black",
          "outline-white", "flat-color", "neon", "pastel", "duotone", "gradient"]

# categoria por gerador (tema do arquivo)
CAT = {
    "icons_animals": "animals", "icons_food": "food",
    "icons_transport_sports": "transport-sports", "icons_tech": "technology",
    "icons_nature_weather": "nature-weather",
    "icons_people_music": "people-music",
    "icons_home_edu_biz_health": "home-education-business-health",
    "icons_arrows_a": "arrows", "icons_arrows_b": "arrows",
    "icons_arts": "arts", "icons_babies": "babies",
    "icons_ball_sports_a": "ball-sports", "icons_ball_sports_b": "ball-sports",
    "icons_books": "books", "icons_clothes": "clothes",
    "icons_construction_a": "construction", "icons_construction_b": "construction",
    "icons_crypto": "crypto", "icons_dinos": "dinosaurs",
    "icons_energy_a": "energy", "icons_energy_b": "energy",
    "icons_faces": "faces", "icons_fantasy": "fantasy",
    "icons_furniture": "furniture", "icons_games": "games",
    "icons_garden": "garden", "icons_gestures": "gestures",
    "icons_holidays": "holidays", "icons_insects": "insects",
    "icons_instruments": "instruments", "icons_jewelry": "jewelry",
    "icons_kitchen": "kitchen", "icons_media": "media",
    "icons_medicine": "medicine", "icons_office": "office",
    "icons_photo": "photography", "icons_professions": "professions",
    "icons_religion": "religion", "icons_science": "science",
    "icons_sea": "sea", "icons_shapes": "shapes", "icons_social": "social",
    "icons_space": "space", "icons_sweets": "sweets", "icons_tools": "tools",
    "icons_toys_a": "toys", "icons_toys_b": "toys", "icons_ui": "ui",
    "icons_water_air": "water-air", "icons_winter": "winter",
    "icons_work_vehicles": "work-vehicles", "icons_worldfood": "world-food",
}

def names_from_file(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            var = node.targets[0].id
            if not (var.isupper() or var in ("ICONS", "NAMES")):
                continue
            v = node.value
            if isinstance(v, ast.List):
                for e in v.elts:
                    if isinstance(e, ast.Tuple) and e.elts and isinstance(e.elts[0], ast.Constant):
                        names.append(e.elts[0].value)
                    elif isinstance(e, ast.Constant) and isinstance(e.value, str):
                        names.append(e.value)
            elif isinstance(v, ast.Dict):
                names += [k.value for k in v.keys if isinstance(k, ast.Constant)]
    return names

# 1) categorias dos 484 originais (reaproveita icons.json 0.2.0)
old = json.load(open(os.path.join(BASE, "icons.json")))
old_cat = {it["name"]: it["category"] for it in old["icons"]}

# 2) dono por nome: gerador que reivindica o conceito (1o em ordem alfabética)
owner = {}
for f in sorted(os.listdir(SRC)):
    if not (f.startswith("icons_") and f.endswith(".py")):
        continue
    mod = f[:-3]
    for n in names_from_file(os.path.join(SRC, f)):
        owner.setdefault(n, mod)

# sufixos conhecidos: o conceito base pertence ao gerador que o reivindica
SUFFIXES = ["-faces", "-gestures", "-shapes", "-ui", "-social", "-crypto",
            "-workvehicles", "-construction", "-energy", "-ballsports",
            "-lift", "-animal"]

def category_of(name):
    # nomes sufixados: o sufixo indica a categoria (ex.: window-ui -> ui).
    # Checado ANTES de old_cat porque o icons.json 0.3.0 já foi gerado uma
    # vez com radio-ui/window-ui classificados pelo dono do nome-base.
    SUFFIX_CAT = {"-faces": "faces", "-gestures": "gestures", "-shapes": "shapes",
                  "-ui": "ui", "-social": "social", "-crypto": "crypto",
                  "-workvehicles": "work-vehicles", "-construction": "construction",
                  "-energy": "energy", "-ballsports": "ball-sports",
                  "-lift": "winter", "-animal": "animals"}
    for s, c in SUFFIX_CAT.items():
        if name.endswith(s):
            return c
    if name in old_cat:
        return old_cat[name]
    if name in owner:
        return CAT.get(owner[name], owner[name])
    return "misc"

# Categorias = subpastas de source/svg/ (1 ícone = 1 categoria).
# catalogo.json é a autoridade; a pasta no disco deve bater com ela.
_cat_of = {}
for _c in json.load(open(os.path.join(BASE, "catalogo.json")))["categories"]:
    for _n in _c["icons"]:
        _cat_of[_n] = _c["name"]

disk = []
for _dp, _ds, _fs in os.walk(os.path.join(SRC, "svg")):
    _rel = os.path.relpath(_dp, os.path.join(SRC, "svg"))
    _cat = "" if _rel == "." else _rel.split(os.sep)[0]
    for _f in sorted(_fs):
        if _f.endswith(".svg"):
            disk.append((_f[:-4], _cat))
disk.sort()
for _name, _cat in disk:
    assert _cat_of.get(_name) == _cat, f"categoria divergente: {_name} (pasta={_cat}, catalogo={_cat_of.get(_name)})"
items = []
for name, cat in disk:
    cat_dir = f"{cat}/" if cat else ""
    items.append({
        "name": name,
        "category": cat or "misc",
        "source": f"source/svg/{cat_dir}{name}.svg",
        "styles": {s: {"svg": f"styles/{s}/svg/{cat_dir}{name}.svg",
                       "png": f"styles/{s}/png/{cat_dir}{name}.png"} for s in STYLES},
    })
out = {"library": "iconoteca", "version": "0.4.0", "total": len(items),
       "styles": STYLES, "icons": items}
json.dump(out, open(os.path.join(BASE, "icons.json"), "w"), ensure_ascii=False, indent=1)
print(f"icons.json: {len(items)} conceitos")

# catalogo.json
cats = {}
for it in items:
    cats.setdefault(it["category"], []).append(it["name"])
catalogo = {"version": "0.4.0", "total": len(items),
            "categories": [{"name": c, "count": len(v), "icons": sorted(v)}
                           for c, v in sorted(cats.items())]}
json.dump(catalogo, open(os.path.join(BASE, "catalogo.json"), "w"), ensure_ascii=False, indent=1)
print(f"catalogo.json: {len(cats)} categorias")

# README.md — substituições precisas + tabela de categorias regenerada
readme = open(os.path.join(BASE, "README.md"), encoding="utf-8").read()
n_cats = len(cats)
readme = readme.replace("**484 icons**", f"**{len(items)} icons**")
readme = readme.replace("62 categories", f"{n_cats} categories")
readme = readme.replace("em 62 categorias", f"em {n_cats} categorias")
readme = readme.replace("**20 categories**", f"**{n_cats} categories**")
readme = readme.replace("the same 484 icon names", f"the same {len(items)} icon names")
readme = readme.replace("for all 484 icons", f"for all {len(items)} icons")
readme = readme.replace("taxonomy: 20 categories", f"taxonomy: {n_cats} categories")
readme = readme.replace("484 source icons", f"{len(items)} source icons")
readme = readme.replace("**484 ícones**", f"**{len(items)} ícones**")
readme = readme.replace("em 20 categorias", f"em {n_cats} categorias")
# tabela de categorias
lines = ["| Category | Icons | Examples |", "|---|---|---|"]
for c, v in sorted(cats.items()):
    ex = ", ".join(f"`{n}`" for n in sorted(v)[:5])
    lines.append(f"| {c} | {len(v)} | {ex} |")
table = "\n".join(lines)
import re as _re
readme = _re.sub(r"\| Category \| Icons \| Examples \|.*?\n\n", table + "\n\n",
                 readme, count=1, flags=_re.S)
open(os.path.join(BASE, "README.md"), "w", encoding="utf-8").write(readme)
print("README.md atualizado")

# docs/CATALOGO.md — regenerado
cat_lines = [f"# Catalog — Catálogo ({len(items)} icons)", "",
             f"The same {len(items)} names exist in all 10 styles; only the style changes.",
             f"Os mesmos {len(items)} nomes existem nos 10 estilos; só o estilo muda.", ""]
for c, v in sorted(cats.items()):
    cat_lines.append(f"## {c} — {len(v)}")
    cat_lines.append("")
    cat_lines.append(", ".join(f"`{n}`" for n in sorted(v)))
    cat_lines.append("")
open(os.path.join(BASE, "docs", "CATALOGO.md"), "w", encoding="utf-8").write("\n".join(cat_lines))
print("docs/CATALOGO.md regenerado")

# CHANGELOG.md — entrada 0.3.0
cl = open(os.path.join(BASE, "CHANGELOG.md"), encoding="utf-8").read()
entry = (f"## [0.3.0] - 2026-12-06\n\n### Adicionado\n"
         f"- Expansões 1 e 2: +{len(items) - 484} conceitos novos em 40 categorias "
         f"(total: {len(items)} conceitos × 10 estilos = {len(items) * 10} SVGs + "
         f"{len(items) * 10} PNGs).\n"
         f"- `icons.json` e `catalogo.json` regenerados ({n_cats} categorias).\n\n"
         f"### Corrigido\n"
         f"- Motor (`styles/engine.py`): parser de path agora suporta os comandos "
         f"`T`/`S` (quadrática/cúbica suaves) — 17 ícones (ex.: `arepa`, `dolphin`, "
         f"`waveform`) falhavam na conversão flat.\n"
         f"- 15 duplicatas de mesmo conceito removidas (ex.: `wrench-construction`, "
         f"`bolt-construction`, `star-of-david-shapes`); arquivos preservados em "
         f"`source/descartados/`. Detalhes em `source/COLISOES-build2.md`.\n\n"
         f"### Validado\n"
         f"- `valida10.py` nos 10 estilos: {len(items)}/{len(items)} em cada estilo, "
         f"0 erros e 0 avisos (SVG + PNG 128 px transparente).\n\n")
if "## [0.3.0]" not in cl:
    cl = cl.replace("# Changelog\n", "# Changelog\n\n" + entry, 1) if cl.startswith("# Changelog") else entry + "\n" + cl
    open(os.path.join(BASE, "CHANGELOG.md"), "w", encoding="utf-8").write(cl)
    print("CHANGELOG.md atualizado (0.3.0)")
print("categorias:", {c: len(v) for c, v in sorted(cats.items())})
