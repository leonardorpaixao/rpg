# RPG ELDER — Prompts de imagem: Medet P. Hxizi

Prompts em inglês (os modelos respondem melhor). Funcionam em Midjourney, Stable Diffusion / SDXL, Flux, DALL·E e similares.

**Âncoras visuais fixas — repita em todos os prompts para manter consistência:**
homem humano, ~22 anos, 1,74 m, porte médio, cabelo escuro na altura do ombro preso atrás, barba curta, olhos claros, cicatriz fina na sobrancelha; armadura de couro batido gasta, capa cinza-esverdeada de lã, arco longo e cimitarra curva, mochila com rolos de mapa; **tatuagem de um olho no dorso da mão direita, traço grosso e anguloso, entrelaçado nórdico**; paleta fria de montanha (cinza-pedra, verde-musgo, marrom-couro, um único ponto de dourado).

---

## 1. Retrato de corpo inteiro (arte de ficha)

```
Full-body character portrait of a lean human ranger, age 22, medium build, 5'8",
dark shoulder-length hair tied back, short beard, weathered studded leather armor,
grey-green wool cloak, longbow across the back, curved scimitar at the hip,
leather map scrolls strapped to a worn backpack, small vials of poison on the belt,
a bold angular Norse-style knotwork EYE tattoo on the back of his right hand,
standing on a snowy mountain pass above the treeline, overcast northern light,
quiet and watchful expression, muted palette of stone grey, moss green and leather brown,
single accent of gold, painterly fantasy illustration, detailed but not glossy,
neutral background, full figure visible --ar 2:3
```

## 2. Retrato de rosto (para o token)

```
Head and shoulders portrait of a lean human ranger, age 22, dark shoulder-length hair
tied back, short beard, pale weathered skin, calm watchful eyes, hood down,
grey-green wool cloak over studded leather, faint scar through one eyebrow,
soft overcast mountain light from the side, painterly fantasy illustration,
muted stone grey and moss green palette, plain dark background, centered composition,
head fills the upper two thirds of the frame --ar 1:1
```

## 3. Token direto (se o modelo aceitar recorte redondo)

```
Circular character token for a tabletop RPG, top-down three-quarter view bust of a
lean human ranger, dark hair tied back, short beard, studded leather armor,
grey-green hood, painterly fantasy art, high contrast against a plain background,
subject centered inside a circle, clean silhouette, no text, no frame, no border
--ar 1:1
```

## 4. Detalhe da tatuagem (arte de apoio)

```
Close-up of a weathered right hand, palm facing down, with a bold black Norse-style
knotwork tattoo of an eye on the back of the hand, thick angular lines, the pupil
formed by an endless knot, faint warm glow along the lines, dark background,
painterly fantasy illustration, high detail
```

## 5. Negative prompt (SD / SDXL / Flux)

```
muscular, bodybuilder, heroic proportions, anime, chibi, cartoon, 3d render, plastic,
glossy skin, neon colors, modern clothing, guns, text, watermark, signature, logo,
border, frame, cropped head, extra fingers, deformed hands, blurry
```

## Ajustes rápidos

| Objetivo | O que mudar |
|---|---|
| Ele parecer resistente, não forte | trocar `lean` por `wiry and durable`, manter `medium build` |
| Mais sombrio | adicionar `dim torchlight, heavy fog, grim atmosphere` |
| Manter o mesmo rosto entre imagens | reaproveitar a semente (`--seed`) ou usar a imagem 2 como referência (`--cref` / img2img com denoise 0.4) |
| Fundo limpo para o token | adicionar `plain flat background, subject isolated` |

---

# Como gerar o token do Roll20

O script `token_roll20.py` transforma qualquer imagem em um PNG circular com transparência.

## Instalação

```bash
pip install pillow
```

## Uso

```bash
# padrão: 512x512, borda dourada
python3 token_roll20.py retrato.png

# ajustando enquadramento e cores
python3 token_roll20.py retrato.png \
  --saida medet_token.png \
  --tamanho 512 \
  --zoom 1.4 \
  --deslocamento-y -0.15 \
  --cor-borda "#C9A227" \
  --espessura 12 \
  --anel-externo "#1B1B1B"
```

## Parâmetros

| Flag | Função |
|---|---|
| `--tamanho` | Lado do PNG. O Roll20 aceita a partir de 280 px; 512 é o ponto ideal. |
| `--zoom` | `1.0` usa o maior quadrado possível. Aumente para aproximar no rosto. |
| `--deslocamento-y` | Negativo sobe o recorte. Use algo entre `-0.1` e `-0.25` para retratos de corpo inteiro. |
| `--cor-borda` | Cor em hexadecimal. Sugestão: dourado `#C9A227` para o personagem, vermelho `#8B1E1E` para inimigos. |
| `--anel-externo` | Anel escuro fino por fora, ajuda a destacar sobre mapas claros. |
| `--sem-sombra` | Remove a sombra suave atrás do círculo. |

## Subindo no Roll20

1. **Art Library → Upload** e envie o PNG.
2. Arraste para o mapa e ajuste para **1×1 quadrado** (tamanho Medium).
3. Em **Token Settings → Bar 1**, ligue em `hp` com valor `14/14`.
4. Em **Advanced**, marque `Nightvision` como desativado (ele não tem visão no escuro) e anote `Percepção passiva 13` no campo de tooltip.
5. Marque `Represents Character` para a ficha, e defina `See` como Controlling Player.

**Dica:** gere dois tokens da mesma arte com bordas diferentes — dourada para o estado normal e vermelha para quando estiver com Marca do Predador ativa. Trocar a imagem no mapa fica mais visível que um marcador de status.
