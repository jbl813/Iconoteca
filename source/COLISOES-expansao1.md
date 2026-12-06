# Colisões — Expansão 1 (1000 ícones)

A Expansão 1 rodou em paralelo com a Expansão 2, que escreve no mesmo
`source/svg/`. Todas as 1000 listas foram pré-verificadas contra os 484
nomes antigos (0 colisões), mas houve colisões com arquivos criados pela
Expansão 2 durante a execução. Nenhum dos 484 ícones antigos foi
sobrescrito. Todos os 1000 conceitos da Expansão 1 existem em disco e
passam na checagem global (XML válido, viewBox, tags, paleta fechada,
≤ 8 KB): 999 com o nome original + 1 renomeado.

## 1. Nome já ocupado — conceito novo renomeado

| Nome original | O que já existia | Decisão |
|---|---|---|
| `gondola` (inverno — teleférico de esqui) | `gondola.svg` — gôndola veneziana (barco), criada pela Expansão 2 antes do lote de inverno | O barco foi mantido; o teleférico foi criado como **`gondola-lift.svg`** (gerado a partir de `icons_winter.py:gondola()`, validado) |

## 2. Arquivos sobrescritos pela Expansão 2 (mesmo conceito, outra versão)

Os arquivos abaixo estão em disco na versão da Expansão 2 — mesmo
conceito, desenho diferente, todos válidos e conferidos visualmente
numa folha de contato própria (todos legíveis e com o conceito correto).
Não houve guerra de escrita: os nomes e conceitos estão certos, só a
autoria do desenho é da outra expansão. Os geradores `icons_<tema>.py`
da Expansão 1 guardam as nossas versões das funções.

- **office (14):** pen, fountain-pen, marker, highlighter, eraser,
  notebook, diary, quill, tape, glue, glue-stick, projector, notepad,
  badge
- **science (4):** vaccine, bone, skeleton, x-ray
- **furniture (1):** crib
- **sea (12):** kayak, canoe, jet-ski, yacht, cruise-ship, ferry,
  speedboat, rowboat, buoy, anchor, pirate-ship, lighthouse

Total: 31 arquivos. Os outros 969 arquivos da Expansão 1 são
byte-idênticos à saída dos seus geradores.
