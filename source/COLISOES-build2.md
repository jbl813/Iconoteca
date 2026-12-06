# Colisões — Build final 0.3.0 (Expansões 1 + 2)

Auditoria de `source/svg/` antes do build: **2451 arquivos** em disco.
Nenhum conceito estava perdido (0 faltando; os 484 originais de `icons.json`
todos presentes; todas as 1936 intenções distintas das expansões com arquivo
em disco). Nenhum arquivo extra sem intenção conhecida.

## Por que 2451 e não 2484

484 (originais) + 1000 (Expansão 1) + 1000 (Expansão 2) = 2484 contagens
por lote, mas 69 nomes foram pretendidos por 2+ geradores. Destes, 35 são o
mesmo conceito com um só arquivo em disco (ex.: `pen`, `anchor`, `kayak`,
`vaccine`, `crib`, `cloud`, `mushroom`) — contados duas vezes pelos lotes,
uma vez no disco. Os outros 34 tinham DOIS arquivos em disco (nome simples
+ sufixado). Desses 34, 19 são conceitos genuinamente diferentes e foram
mantidos os dois; 15 eram o mesmo conceito desenhado duas vezes e foram
reduzidos a um (arquivos movidos para `source/descartados/`, não apagados).

**Total final: 2436 conceitos únicos.**

## Pares com dois arquivos — mantidos os dois (conceitos diferentes)

| Nome simples | Sufixado | Por quê são diferentes |
|---|---|---|
| alien | alien-faces | personagem alienígena x rosto alien |
| angel | angel-faces | anjo personagem x rosto de anjo |
| blush | blush-faces | maquiagem (blush) x rosto corado |
| devil | devil-faces | diabo personagem x rosto de diabo |
| ghost | ghost-faces | fantasma personagem x rosto de fantasma |
| skull | skull-faces | crânio (anatomia) x caveira (emoji) |
| vampire | vampire-faces | vampiro personagem x rosto de vampiro |
| zombie | zombie-faces | zumbi personagem x rosto de zumbi |
| cricket | cricket-ballsports | inseto grilo x esporte críquete |
| gondola | gondola-lift | barco gôndola x teleférico de esqui |
| mouse | mouse-animal | mouse de computador x roedor |
| bull | bull-crypto | touro (animal) x mercado em alta |
| diamond | diamond-shapes | gema x losango geométrico |
| nail-polish | nail-polish-gestures | frasco de esmalte x mão com unhas pintadas |
| radio | radio-ui | aparelho de rádio x botão de rádio (UI) |
| window | window-ui | janela de casa x janela de interface |
| crescent | crescent-shapes | lua crescente (símbolo) x crescente geométrico |
| cross | cross-shapes | cruz (religião) x cruz geométrica |
| crane | crane-workvehicles | guindaste de torre x caminhão-guindaste |

## Pares com dois arquivos — reduzidos a um (mesmo conceito)

Mantido o arquivo de nome simples (nome canônico); o sufixado foi movido
para `source/descartados/`. Conferência visual feita em folha de contato
própria (`/tmp/pares.png`): os dois desenhos de cada par são o mesmo objeto.

| Mantido | Descartado | Motivo |
|---|---|---|
| star-of-david | star-of-david-shapes | mesmo símbolo; o simples é mais cheio/legível |
| yin-yang | yin-yang-shapes | mesmo símbolo |
| compost-bin | compost-bin-energy | o `-energy` lê como vaso de planta, não como composteira |
| radiation | radiation-energy | mesmo símbolo |
| bolt | bolt-construction | mesmo parafuso; o simples é vertical e mais claro |
| drill | drill-construction | mesma furadeira |
| nut | nut-construction | mesma porca; a simples é hexagonal e legível, a outra é um cubo |
| pliers | pliers-construction | mesmo alicate |
| saw | saw-construction | mesma serra |
| screwdriver | screwdriver-construction | mesma chave de fenda |
| toolbox | toolbox-construction | mesma caixa de ferramentas |
| wrench | wrench-construction | mesma chave inglesa |
| safety-goggles | safety-goggles-construction | mesmos óculos de proteção |
| forklift | forklift-workvehicles | mesma empilhadeira; a simples é mais legível |
| outbox | outbox-social | o `-social` lê como vaso/vela, não como caixa de saída |
