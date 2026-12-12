# Volume 1: arquivos para a KDP

Gerados em 12/12/2026, com tudo que o autor confirmou: nome Rodrigo Niskier, dedicatória à Erika e à Sophia,
introdução com o texto dele e os links das redes @eumesintohoje, biografia da contracapa com "Prof.", ano 2027 e aviso de uso de IA.

| Arquivo | Para quê |
|---|---|
| `miolo-impresso.pdf` | Miolo do livro impresso (5,5 x 8,5 pol., 304 páginas, fontes incorporadas) |
| `capa-impresso.pdf` | Capa inteira do impresso (12,010 x 8,750 pol., lombada 0,760 pol., papel creme, com sangria) |
| `ebook.epub` | Miolo do eBook Kindle |
| `capa-ebook.jpg` | Capa do eBook (1600 x 2560) |

## Falta só o ISBN do impresso

A KDP dá um ISBN gratuito quando o livro impresso é cadastrado na conta do autor. Depois:
1. colocar o número em `livro/pt/livro.yml` (campo `isbn_impresso`);
2. rodar `python3 scripts/construir.py --volume 1 --nome volume1-final` e copiar o PDF para cá.
Sem o ISBN, a página de direitos simplesmente não mostra a linha do ISBN. O eBook não precisa de ISBN.

## Na KDP

- Papel creme, tamanho 5,5 x 8,5 pol., sem sangria no miolo. Se escolher papel branco, a capa precisa ser refeita (a lombada muda).
- Declarar o uso de IA no texto e nas imagens da capa.
