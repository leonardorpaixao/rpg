# rpg

Fichas, lore e material de mesa.

```
.
├── index.html                       página inicial, lista as mesas
└── 5.5/                             D&D 5.5 (edição 2024)
    └── mesa-elder/
        └── medet-p-hxizi/
            ├── index.html           lore ilustrada (página publicada)
            ├── ficha.md             mesmo conteúdo em markdown
            ├── prompts-imagem.md    prompts de geração de arte
            ├── token_roll20.py      script que gera os tokens circulares
            └── img/                 artes e tokens
```

## Publicar no GitHub Pages

1. Crie um repositório chamado `rpg` e envie o conteúdo desta pasta.

   ```bash
   git init
   git add .
   git commit -m "Medet P. Hxizi"
   git branch -M main
   git remote add origin git@github.com:SEU-USUARIO/rpg.git
   git push -u origin main
   ```

2. No repositório: **Settings → Pages**. Em *Source*, escolha `Deploy from a branch`; em *Branch*, `main` e pasta `/ (root)`. Salve.

3. Em um ou dois minutos o site fica no ar:

   - `https://SEU-USUARIO.github.io/rpg/`
   - `https://SEU-USUARIO.github.io/rpg/5.5/mesa-elder/medet-p-hxizi/`

O repositório precisa ser público para o Pages funcionar no plano gratuito.

## Gerar novos tokens

```bash
pip install pillow
cd 5.5/mesa-elder/medet-p-hxizi
python3 token_roll20.py img/rosto.jpg \
  --saida img/token-novo.png --zoom 1.3 --deslocamento-y -0.13 \
  --cor-borda "#C9A227" --espessura 10 --anel-externo "#141414"
```

## Adicionar outro personagem

Crie `5.5/mesa-elder/nome-do-personagem/` com o mesmo formato e acrescente um link na lista de `index.html`.
