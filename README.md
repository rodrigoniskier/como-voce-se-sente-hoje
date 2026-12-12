# Como você se sente hoje?

Livro devocional de Rodrigo Niskier, em **3 volumes de 4 capítulos** (volume 1: capítulos 1 a 4; volume 2: 5 a 8; volume 3: 9 a 12). São 12 capítulos de **30 dias contra uma dor** (ansiedade, solidão, esgotamento, comparação, culpa, medo do futuro, vazio de sentido, luto, raiva, distração digital, rejeição e desconfiança da igreja), com meditação, oração, prática, pergunta para pequeno grupo e um adendo "Para se aprofundar" em cada dia. Publicação prevista na Amazon KDP (eBook e impresso), primeiro em português, depois em inglês e espanhol.

## Onde está cada coisa

| Pasta ou arquivo | O que tem |
|---|---|
| `GUIA-DE-ESTILO.md` | As regras do autor para todos os dias: ordem, linguagem, citações |
| `livro/pt/livro.yml` | Título, autor, créditos, versão bíblica e os capítulos de cada volume |
| `livro/pt/00-como-usar.md` | Página "Como usar este livro" |
| `livro/pt/capNN-tema/` | Um capítulo: `capitulo.yml` (semanas), `00-abertura.md` e um arquivo por dia (`dia01.md` ... `dia30.md`) |
| `layout/impresso.css` | Layout do impresso (5,5 x 8,5 pol., miolo P&B) |
| `layout/ebook.css` | Estilo do eBook |
| `layout/fontes/` | EB Garamond e Josefin Sans (licença SIL OFL, livres para uso comercial e embutidas no PDF) |
| `scripts/construir.py` | Gera o PDF do impresso e o EPUB |
| `scripts/contar_citacoes.py` | Conta os versículos citados por versão |
| `notas/` | Plano dos capítulos, pontos para revisão do autor e contagem de citações (não vão para o livro) |
| `amostras/` | PDF e EPUB gerados para conferência |

## Como gerar o livro

```
python3 -m pip install -r requirements.txt     # e o pandoc, para o EPUB
python3 scripts/construir.py --volume 1         # volume 1 (pula capítulos ainda não escritos)
python3 scripts/construir.py --cap 1            # só o capítulo 1
python3 scripts/contar_citacoes.py              # atualiza notas/citacoes-resumo.md
```

Os arquivos saem em `saida/` (fora do Git). O script avisa se algum dia passar de duas páginas. Para escrever um dia novo, copie um `diaNN.md` existente e siga o `GUIA-DE-ESTILO.md`.

## Layout do impresso

- Formato 5,5 x 8,5 pol. (13,97 x 21,59 cm), próximo do 14 x 21 cm comum no Brasil, sem sangria.
- Margens: interna 0,72 pol., externa 0,55 pol. (a KDP pede no mínimo 0,625 pol. de margem interna para livros de 301 a 500 páginas).
- Cada dia ocupa duas páginas, lado a lado: começa sempre numa página par, para o leitor ver o dia inteiro com o livro aberto. Na ordem: semana e número do dia, título, texto bíblico em quadro, meditação com letra capitular, oração em itálico com fio lateral, passos numerados em círculos, pergunta do grupo em quadro, e o adendo em corpo menor.
- Abertura de capítulo e de semana em página ímpar; uma página de anotações pautada no fim de cada semana.
- Cabeçalhos: o título do livro nas páginas pares e o título do dia nas ímpares.
