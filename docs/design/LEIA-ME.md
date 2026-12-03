# Artes do README

`art.html` tem todas as artes (banner, como funciona, ficha, rodapé e prévia social). A mascote do frasquinho é original deste projeto.

Para gerar os PNGs de novo:

1. Coloque as fontes **Fredoka** e **Poppins** (Google Fonts, licença OFL) em uma pasta `fonts/` ao lado da pasta `design/`, com os nomes usados no `@font-face` do `art.html` (pacotes `@fontsource/fredoka` e `@fontsource/poppins`).
2. Instale o Playwright (`pip install playwright && playwright install chromium`).
3. Rode `python3 render.py art.html out`.

Paleta: rosa `#ff5fa2` · rosa claro `#ffe1ee` · rosa médio `#ffb3d1` · fundo `#fff8fb` · tinta `#2a1a33` · azul `#3fb6f0` · verde `#5fcb3c`.
