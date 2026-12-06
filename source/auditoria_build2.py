#!/usr/bin/env python3
"""Auditoria da Iconoteca — Expansões 1+2 (build 0.3.0).
Enumera intenções de conceito de todos os geradores (AST: ICONS/NAMES),
compara com o disco e com icons.json (484 originais).
NÃO escreve em source/svg/.
"""
import ast, json, os, sys
from collections import defaultdict

BASE = os.path.expanduser("~/workspace/iconoteca")
SRC = os.path.join(BASE, "source")
SVGDIR = os.path.join(SRC, "svg")

ORIGINAL_LOTS = {"icons_animals", "icons_food", "icons_transport_sports",
                 "icons_tech", "icons_nature_weather", "icons_people_music",
                 "icons_home_edu_biz_health"}

SUFFIXES = ["-faces", "-gestures", "-shapes", "-ui", "-social", "-crypto",
            "-workvehicles", "-construction", "-energy", "-ballsports",
            "-lift", "-animal"]

def names_from_file(path):
    """Retorna nomes de qualquer lista/dict de nível superior (ICONS, NAMES,
    ANIMALS, FACES, WINTER, ...) com (nome, fn) ou nomes diretos."""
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

intent = defaultdict(list)   # nome pretendido -> [arquivos geradores]
for f in sorted(os.listdir(SRC)):
    if not (f.startswith("icons_") and f.endswith(".py")):
        continue
    mod = f[:-3]
    names = names_from_file(os.path.join(SRC, f))
    if not names:
        print(f"AVISO: {f} sem ICONS/NAMES de nível superior", file=sys.stderr)
    for n in names:
        intent[n].append(mod)

disk = {fn[:-4] for fn in os.listdir(SVGDIR) if fn.endswith(".svg")}
icons484 = json.load(open(os.path.join(BASE, "icons.json")))["icons"]
base484 = {it["name"] for it in icons484}

print(f"intencoes distintas (todos os geradores): {len(intent)}")
print(f"arquivos em disco: {len(disk)}")
print(f"nomes em icons.json: {len(base484)}")

# 1) originais 484 presentes?
missing_base = sorted(n for n in base484 if n not in disk)
print(f"\n[ORIGINAIS] faltando em disco: {len(missing_base)} -> {missing_base}")

# 2) intenções de expansão (exclui lotes originais) sem arquivo correspondente
exp_files = {m for m in set(sum(intent.values(), [])) if m not in ORIGINAL_LOTS}
exp_intents = {n for n, mods in intent.items()
               if any(m in exp_files for m in mods)}
print(f"intencoes de expansao distintas: {len(exp_intents)}")

def on_disk(name):
    if name in disk:
        return name
    for s in SUFFIXES:
        if name + s in disk:
            return name + s
    return None

missing_exp = {}
for n in sorted(exp_intents):
    if n in base484:
        continue  # nome já coberto pelos 484 originais (duplicata de conceito)
    if on_disk(n) is None:
        missing_exp[n] = intent[n]
print(f"[EXPANSAO] intencoes sem arquivo em disco (nem com sufixo): {len(missing_exp)}")
for n, mods in missing_exp.items():
    print("  FALTA:", n, "<-", mods)

# 3) duplicatas: mesmo nome pretendido por 2+ geradores (expansão)
dups = {n: mods for n, mods in intent.items() if len(set(mods)) > 1}
print(f"\n[DUPLICATAS] nomes pretendidos por 2+ geradores: {len(dups)}")
for n, mods in sorted(dups.items()):
    print(f"  {n}: {sorted(set(mods))} -> disco: {on_disk(n)}")

# 4) arquivos em disco não reivindicados por nenhuma intenção nem pelos 484
all_intents = set(intent) | base484
extra = sorted(d for d in disk if d not in all_intents
               and not any(d == n + s for n in all_intents for s in SUFFIXES))
print(f"\n[EXTRAS] arquivos em disco sem intencao conhecida: {len(extra)}")
for e in extra:
    print("  EXTRA:", e)

# 5) contagem esperada de únicos
expected_unique = set()
for n in base484:
    expected_unique.add(n)
for n in exp_intents:
    if n in base484:
        continue
    hit = on_disk(n)
    expected_unique.add(hit if hit else n)
print(f"\nconceitos unicos esperados (484 + expansoes resolvidas): {len(expected_unique)}")
print(f"arquivos em disco: {len(disk)} | diferenca: {len(expected_unique) - len(disk)}")
json.dump({"missing_exp": missing_exp, "dups": {k: sorted(set(v)) for k, v in dups.items()},
           "extra": extra, "missing_base": missing_base,
           "expected_unique": len(expected_unique)},
          open("/tmp/auditoria.json", "w"), ensure_ascii=False, indent=1)
print("\nrelatorio salvo em /tmp/auditoria.json")
