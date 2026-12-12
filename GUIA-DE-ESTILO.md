# Guia de estilo do livro “Como você se sente hoje?”

Este guia reúne as decisões do autor, Prof. Rodrigo Niskier, para todos os 360 dias do livro. Quem escrever ou revisar um dia segue este guia.

## O livro

- **3 volumes de 4 capítulos** (volume 1: capítulos 1 a 4; volume 2: 5 a 8; volume 3: 9 a 12).
- 12 capítulos, cada um com **30 dias contra uma dor**: 1 ansiedade; 2 solidão; 3 esgotamento (com a idolatria do sucesso); 4 comparação (com a vergonha do corpo); 5 culpa; 6 medo do futuro; 7 vazio de sentido; 8 luto; 9 raiva (com relacionamentos rompidos e perdão); 10 distração digital; 11 rejeição (com relacionamentos rompidos e abandono); 12 desconfiança da igreja (com o desânimo na fé).
- Para leitura pessoal e para pequenos grupos.
- Interpretação bíblica reformada: a Escritura explica a Escritura, o texto é lido no seu contexto, Cristo é o centro, a graça vem antes da obediência.
- **Âncora:** o livro é um bálsamo, ainda que confronte, em amor, o pecado. Consolo verdadeiro, nunca autoajuda; confronto verdadeiro, nunca acusação.
- **Capítulo 12:** a igreja é o povo de Deus (conceito bíblico original), não o lugar nem a liturgia. O povo de Deus pode se reunir em qualquer lugar apropriado, até em duas ou três pessoas. Seguimos o ensino de Cristo em João 4.21-24: Deus quer ser adorado em Espírito e em verdade, seja qual for o lugar.

## A ordem de cada dia (regra do autor)

Quem está sofrendo quer o consolo primeiro e saber, na prática, o que fazer. Por isso o contexto e a explicação do texto ficam no fim, como adendo.

**Dias curtos (decisão do autor):** cada dia cabe em duas páginas do impresso, lado a lado (o dia abre sempre numa página par). O modelo é o Dia 1 do capítulo 1. Somando as seções abaixo, o dia tem no máximo **400 palavras**, sem contar o texto bíblico; se o texto bíblico passar de 50 palavras, tire do dia o que passar (ex.: texto de 70 palavras, dia de até 380). O script de montagem avisa quando um dia passa de duas páginas.

1. **Título do dia**, curto, em forma de convite ou de verdade consoladora (ex.: “Leve tudo a Deus”).
2. **Texto bíblico** (na versão indicada). Se a passagem for longa, uma linha curta “Leia também…” (opcional).
3. **Meditação** (150 a 175 palavras, 4 a 6 parágrafos curtos). Começa pela pessoa e pela dor, muitas vezes com a pergunta “Como você se sente hoje?” ou uma cena concreta. Consola primeiro. Depois, quando o texto pedir, confronta com amor. Termina numa frase curta de descanso.
4. **Oração** (40 a 50 palavras, um parágrafo): quem Deus é, confissão honesta, pedido e gratidão. Pode ter um espaço para o leitor completar, entre colchetes e em itálico.
5. **Para praticar hoje** (45 a 55 palavras): 3 passos numerados, curtos, com o verbo em negrito no início.
6. **Para o pequeno grupo**: uma única pergunta aberta (até 20 palavras).
7. **Para se aprofundar** (80 a 95 palavras): 2 ou 3 blocos de uma ou duas frases, cada um com um título curto em negrito. Sem frase de abertura.

O bloco `::: cuidado` (até 35 palavras) entra no fim de “Para praticar hoje”, no máximo uma vez por semana.

## Linguagem

- Só termos que um leigo entenda. Nada de palavras gregas ou hebraicas transliteradas soltas, nada de “exegese”, “hermenêutica”, “escatologia”, “aoristo”, “quiasmo”. Se for preciso falar da palavra original, diga “a palavra que Paulo usa significa…”.
- Ao citar Calvino, Lutero, Spurgeon, Agostinho, o Catecismo de Westminster ou outros, apresente quem é (“João Calvino, pastor e reformador do século XVI”) na primeira vez do capítulo, e explique a ideia em palavras simples. Cite apenas o que você tem segurança de que o autor disse; se não tiver, parafraseie sem atribuir.
- Segunda pessoa (“você”) com o leitor; “nós” quando o autor se inclui. Frases curtas. Português do Brasil.
- Deus: pronomes com inicial maiúscula na oração (“Tu”, “Te”, “Ele”, “dEle”).
- Aspas curvas (“ ”), travessão evitado (use vírgulas, dois-pontos ou frases novas).
- Nunca prometer cura, prosperidade ou fim imediato do problema. A promessa é a presença, o cuidado e a paz de Deus.
- Quando a dor puder ser também doença (ansiedade, depressão, luto prolongado), lembre com cuidado, no máximo uma vez por semana, que buscar médico ou psicólogo não é falta de fé. Use o bloco `::: cuidado`.

## Citações bíblicas e direitos

- Versão principal em português: Almeida Revista e Atualizada, 2ª ed. (ARA), Sociedade Bíblica do Brasil. Limite que encontramos (a confirmar com a SBB): até 500 versículos sem autorização formal, desde que não passe de 50% de um livro da Bíblia nem de 25% da publicação.
- Cite poucos versículos por dia (em geral de 1 a 4, até 50 palavras). Para passagens longas, cite o trecho central e indique o restante em “Leia também…”.
- Todo versículo citado entra no campo `versiculos` do cabeçalho do dia. O script `scripts/contar_citacoes.py` soma os versículos por versão.
- Quando o limite da ARA esgotar, o autor decide entre a Almeida Corrigida Fiel (ACF, limite de 1.100 versículos) e tradução própria do original.
- Referências bíblicas no formato brasileiro: “Filipenses 4.6-7”, “Mateus 6.25-34”; dentro do texto, “(v. 5)” ou “(1.7, 13)”.

## Formato dos arquivos

Cada dia é um arquivo `livro/pt/capNN-tema/diaNN.md`, com cabeçalho YAML:

```yaml
---
dia: 2
semana: 1
titulo: "Ele cuida de você"
referencia: "1 Pedro 5.6-7"
versao: ARA
versiculos: ["1Pe 5.6", "1Pe 5.7"]
texto: |
  Texto bíblico exatamente como na versão, sem números de versículo.
leia_tambem: "Leia também ..."   # opcional
---
```

Depois vêm as seções `## Meditação`, `## Oração`, `## Para praticar hoje`, `## Para o pequeno grupo` e `## Para se aprofundar`, nessa ordem. Blocos especiais:

```
::: cuidado
Texto do aviso de cuidado com a saúde.
:::
```

Notas para o autor (fontes, dúvidas, pontos a conferir) não vão no dia: vão em `notas/capNN.md`.

Quais capítulos entram em cada volume está em `livro/pt/livro.yml`, na lista `volumes`.
