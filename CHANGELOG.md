# Changelog

## [0.4.0] - 2026-12-06

### Adicionado
- Categorização dentro dos pacotes: fontes em `source/svg/<categoria>/` e cada estilo em `styles/<estilo>/svg/<categoria>/` e `png/<categoria>/` (60 categorias, um ícone pertence a exatamente uma categoria, `catalogo.json` como autoridade; nenhum ícone ficou sem categoria, nenhum foi para `misc`).
- `valida10.py` agora checa o conteúdo desenhado em 2..126 (incluindo meia-largura do traço; tolerância de 0,5 px pelo achatamento das curvas), exceto as 5 exceções de `source/TIGHTEN.md`; e aceita a pasta do estilo (`styles/<estilo>`, com `svg/` e `png/`) como na documentação.
- Folhas de contato regeneradas por estilo (grade 15×N, 64 px + nome; fundo escuro para flat-white, outline-white e neon, com extra escura para os demais).

### Alterado
- Revisão 2, parte 1: fontes apertadas ao máximo — bbox real do conteúdo (incluindo meia-largura do traço) em ~6..122, centrada em (64, 64), média 1,078x (detalhes em `source/TIGHTEN.md`). 5 exceções não apertadas por desenho: `divider-left`, `divider-middle`, `divider-right`, `eclipse`, `milky-way`.
- `icons.json`, `catalogo.json`, `README.md` e `docs/CATALOGO.md` atualizados para os caminhos com categoria e versão 0.4.0. Corrigido: são 60 categorias, não 62 como dizia o README.

### Corrigido
- Motor (`styles/engine.py`): compatível com shapely 2.x — o `make_valid` pode devolver `GeometryCollection` e o motor agora extrai só a parte poligonal (63 ícones falhavam nos flats e 34 no flat-color, ex.: `astronaut`, `burger`, `trophy`).
- Motor: fills duplicados idênticos não se anulam mais como "furos" no flat — em 0.3.0 o flat de `eye` e `terminal` era só a faísca (16 fontes têm fills duplicados; todos os 16 ganharam cobertura no flat).
- Motor: `divider-dots` no outline não sai mais vazio — o caso especial de linhas só vale para `divider-left`/`middle`/`right`.

### Validado
- `valida10.py` nos 10 estilos: 2436/2436 em cada estilo, 0 erros e 0 avisos (SVG + PNG 128 px transparente, com checagem de bbox 2..126).
- Varredura de cobertura de tinta nos 24.360 PNGs: nenhum ícone vazio ou saturado (só `eye`/`terminal` no flat e `divider-dots` no outline estavam quebrados — corrigidos acima).

## [0.3.0] - 2026-12-06

### Adicionado
- Expansões 1 e 2: +1952 conceitos novos em 40 categorias (total: 2436 conceitos × 10 estilos = 24360 SVGs + 24360 PNGs).
- `icons.json` e `catalogo.json` regenerados (62 categorias).

### Corrigido
- Motor (`styles/engine.py`): parser de path agora suporta os comandos `T`/`S` (quadrática/cúbica suaves) — 17 ícones (ex.: `arepa`, `dolphin`, `waveform`) falhavam na conversão flat.
- 15 duplicatas de mesmo conceito removidas (ex.: `wrench-construction`, `bolt-construction`, `star-of-david-shapes`); arquivos preservados em `source/descartados/`. Detalhes em `source/COLISOES-build2.md`.

### Validado
- `valida10.py` nos 10 estilos: 2436/2436 em cada estilo, 0 erros e 0 avisos (SVG + PNG 128 px transparente).


## [0.2.0] - 2026-12-06

### Added
- 334 new source icons in 7 batches: animals (50), food (50), transport & sports (50), technology (50), nature & weather (50), home / education / business / health (50) and people & music (51). Total: **484 unique concepts** in 20 categories.
- Full build: all 10 styles rendered for all 484 icons — 4,840 SVGs + 4,840 PNGs (128×128, transparent).
- Contact sheet per style (`styles/<style>/folha-de-contato.png`, 15×N grid at 64 px + name; dark background for flat-white, outline-white and neon, light for the rest, plus a dark extra for the light styles).
- `source/COLISOES.md`: audit of the 18 duplicate names found across parallel batches and how each was resolved.
- `mouse-animal`: the animals-batch rodent kept its own name; the computer mouse from tech keeps `mouse`.
- `icons.json` now indexes all 484 icons with the paths of the 10 styles; `catalogo.json` has the 20-category taxonomy with real counts.

### Fixed
- Collisions: 17 duplicate drawings resolved by keeping the most legible version (10 lot versions kept, 6 seed versions restored, 1 nature version chosen over food for `mushroom`).
- Style engine: `flat-color` no longer leaves a dark `#1B2433` outline on icons with no dominant family (`fog`, `tornado`) — the fallback is now neutral `#8A97B1`.
- Engine and validator now read the full catalog from `source/svg/` instead of only the 150 seed names.

### Validated
- `styles/valida10.py` on all 10 styles (SVG + PNG): **484/484 in each style, 0 errors, 0 warnings**.

## [0.1.0] - 2026-12-06

### Added
- Foundation of the Iconoteca: repository structure, README, NOTICE, MIT LICENSE, docs.
- Seed set: 150 source icons in Lineal Color (`source/svg/`), renamed to generic English kebab-case names (`rename_map.json`).
- Taxonomy: 8 categories (`catalogo.json`) and machine-readable index (`icons.json`).
- Style engine (`styles/engine.py`): derives 10 styles from the Lineal Color source — lineal-color, flat-black, flat-white, outline-black, outline-white, flat-color, neon, pastel, duotone, gradient. Double-stroke underlays are preserved in styles 1, 7, 8, 9 and 10; `star-empty` is a star ring in the flat styles.
- Validator (`styles/valida10.py`): validates all 10 styles (viewBox, allowed tags — including `defs`/`linearGradient` for gradient — palettes, size limits, PNG 128×128 transparent).
- Engine test: 5 seed icons × 10 styles validated with 0 errors and 0 warnings.
