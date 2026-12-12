# Abertura do volume 1: para o autor confirmar

A abertura (páginas 1 a 13 do PDF) tem, nesta ordem: falsa folha de rosto, folha de rosto, página de direitos, dedicatória, introdução "Antes de começar", "Como usar este livro" (sozinho e em pequeno grupo) e sumário.

Itens que dependem de você:

1. **Nome do autor.** Usei "Rodrigo Niskier" na capa, na folha de rosto e na assinatura da introdução. Se preferir "Prof. Rodrigo Niskier", é só trocar em `livro/pt/livro.yml` (campo autor) e na introdução.
2. **Dedicatória.** Está com um texto entre colchetes em `livro/pt/00-dedicatoria.md`. Escreva a sua ou apague o texto para não ter dedicatória.
3. **Introdução.** Escrevi na sua voz, em primeira pessoa, em `livro/pt/00-introducao.md`. Revise tudo, principalmente a frase sobre fazer a pergunta "há anos, na sala de aula e nas conversas com irmãos".
4. **Biografia da contracapa.** "Prof. Rodrigo Niskier é professor e produz conteúdo didático de Teologia, Saúde e Tecnologia." Ajuste em `scripts/capa.py` (variável BIO).
5. **Aviso de inteligência artificial** na página de direitos: "Este livro foi escrito com o auxílio de ferramentas de inteligência artificial, com revisão e responsabilidade do autor." Fica em `livro/pt/livro.yml` (campo nota_ia); apague o campo se não quiser o aviso no livro (a declaração na KDP é separada).
6. **Crédito da ARA.** A página de direitos usa o crédito da SBB e diz "Texto utilizado com autorização". Confirme com a SBB o texto exato que ela pede e se o uso (214 versículos no volume 1) precisa de pedido formal. Se não houver autorização por escrito, troque essa frase.
7. **Ano, edição e ISBN.** Estão entre colchetes em `livro/pt/livro.yml`. A KDP fornece um ISBN gratuito para o impresso.
8. **Papel.** A capa foi calculada para papel creme. Em papel branco a lombada fica mais fina e a capa precisa ser gerada de novo.

## Capas com arte de IA (12/12/2026)

- Cinco opções com arte do ChatGPT e do Gemini estão em `capa/volume1-opcoes-ia-frente.png`.
- Se a capa escolhida usar uma dessas artes, declarar na KDP que as imagens foram geradas por IA
  (além do texto, que já está na declaração).
- A arte escolhida precisa ser refeita em resolução maior para o impresso (300 dpi).


## Fechamento do volume 1 (12/12/2026)

- **Crédito da ARA: resolvido.** A política da SBB, como reproduzida na página de copyright do site Bíblia Online
  (pesquisa.biblia.com.br/pt-BR/copyright), permite até 500 versículos por publicação sem autorização formal,
  desde que não passe de 50% de um livro da Bíblia nem de 25% da publicação. O volume 1 usa 214 versículos.
  O crédito atual (Copyright © SBB 1993, Todos os direitos reservados, Texto utilizado com autorização) é o que a página mostra.
  Cada volume é uma publicação separada, então o limite vale para cada um.
- **ISBN:** só o impresso precisa. A KDP dá um ISBN gratuito quando o autor cadastra o livro impresso na conta dele;
  depois é só colocar o número em `livro/pt/livro.yml` e gerar o PDF de novo. O eBook do Kindle não precisa de ISBN.
