# Capas do volume 1: opções para escolher

Três opções, todas feitas só com tipografia (EB Garamond e Josefin Sans, licença livre OFL) e desenhos vetoriais criados aqui. Nenhuma imagem de terceiros.

- **Opção A, Aurora:** céu do anoitecer ao amanhecer, com o sol nascendo.
- **Opção B, Bálsamo:** fundo creme, moldura fina e um ramo de oliveira.
- **Opção C, Janela:** noite azul com uma janela acesa.

Comparação das três frentes: `volume1-opcoes-frente.png`.

## Arquivos de cada opção

- `volume1-opcao-X-ebook.jpg`: frente do eBook, 1600 x 2560 px (proporção 1:1,6 recomendada pela KDP).
- `volume1-opcao-X-impresso.pdf`: capa inteira do livro impresso (contracapa, lombada e frente), para enviar à KDP.
- `volume1-opcao-X-impresso-previa.png`: prévia da capa inteira.

## Medidas do impresso (KDP)

- Livro 5,5 x 8,5 polegadas, 304 páginas, miolo preto e branco em papel creme.
- Lombada: 304 x 0,0025 = 0,76 polegada. Em papel branco seria 0,685 polegada.
- Capa inteira com sangria de 0,125 polegada: 12,01 x 8,75 polegadas.
- A área do código de barras (canto inferior direito da contracapa, 2 x 1,2 polegadas) fica livre: a KDP coloca o código.

Se o número de páginas mudar, gere de novo: `python3 scripts/capa.py --volume 1 --paginas N` (acrescente `--papel branco` se escolher papel branco). Antes de enviar, confira com o gerador de modelo de capa da própria KDP.

Na versão final, os fundos em degradê serão gerados em 300 dpi (as opções usam 200 dpi para a prévia).

## Opções com arte de IA

`python3 scripts/capa_ia.py --volume 1 --paginas 304` usa as artes de `capa/arte-ia/` (sem texto) e gera,
para cada uma, `volume1-ia-<nome>-ebook.jpg` (1600 x 2560) e `volume1-ia-<nome>-impresso.pdf` (capa inteira
da KDP; contracapa e lombada com a própria arte desfocada). Comparação: `volume1-opcoes-ia-frente.png`.
Os pedidos feitos a cada ferramenta estão em `capa/arte-ia/PROMPTS.md`.


## Capa escolhida para o volume 1: Águas tranquilas (12/12/2026)

Escolha do autor: a opção 2 da ChatGPT, o lago calmo com névoa ao amanhecer.

- Arte final: `arte-ia/chatgpt-2-aguas-alta.png` (1664 x 2496). O Gemini refez em alta resolução a imagem original da ChatGPT, mantendo a mesma composição.
- A frente do impresso é levada a 300 dpi no script (a arte tem cerca de 285 dpi nativos na altura de 8,75 pol.).
- Arquivos finais:
  - `volume1-capa-final-ebook.jpg` (1600 x 2560, para o Kindle)
  - `volume1-capa-final-impresso.pdf` (capa inteira 12,010 x 8,750 pol., lombada 0,760 pol., 304 páginas em papel creme, com sangria)
  - `volume1-capa-final-impresso-previa.png` (prévia)
- Para refazer: `python3 scripts/capa_ia.py --volume 1 --paginas 304 --artes chatgpt-2-aguas-alta` e renomear as saídas para `volume1-capa-final-*`.
- Se o número de páginas mudar, refazer o impresso, porque a lombada muda.
- Na KDP, declarar a capa como imagem gerada por IA.
