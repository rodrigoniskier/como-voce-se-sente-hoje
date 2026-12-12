# Guia de estilo do livro “Como você se sente hoje?”

Este guia reúne as decisões do autor, Prof. Rodrigo Niskier, para todos os 360 dias do livro. Quem escrever ou revisar um dia segue este guia.

## O livro

- 12 capítulos, cada um com **30 dias contra uma dor**: 1 ansiedade; 2 solidão; 3 esgotamento (com a idolatria do sucesso); 4 comparação (com a vergonha do corpo); 5 culpa; 6 medo do futuro; 7 vazio de sentido; 8 luto; 9 raiva (com relacionamentos rompidos e perdão); 10 distração digital; 11 rejeição (com relacionamentos rompidos e abandono); 12 desconfiança da igreja (com o desânimo na fé).
- Para leitura pessoal e para pequenos grupos.
- Interpretação bíblica reformada: a Escritura explica a Escritura, o texto é lido no seu contexto, Cristo é o centro, a graça vem antes da obediência.
- **Âncora:** o livro é um bálsamo, ainda que confronte, em amor, o pecado. Consolo verdadeiro, nunca autoajuda; confronto verdadeiro, nunca acusação.
- **Capítulo 12:** a igreja é o povo de Deus (conceito bíblico original), não o lugar nem a liturgia. O povo de Deus pode se reunir em qualquer lugar apropriado, até em duas ou três pessoas. Seguimos o ensino de Cristo em João 4.21-24: Deus quer ser adorado em Espírito e em verdade, seja qual for o lugar.

## A ordem de cada dia (regra do autor)

Quem está sofrendo quer o consolo primeiro e saber, na prática, o que fazer. Por isso o contexto e a explicação do texto ficam no fim, como adendo.

1. **Título do dia**, curto, em forma de convite ou de verdade consoladora (ex.: “Leve tudo a Deus”).
2. **Texto bíblico** (na versão indicada) e, se a passagem for longa, uma linha “Leia também…” apontando o trecho completo na Bíblia do leitor.
3. **Meditação** (400 a 550 palavras). Começa pela pessoa e pela dor, muitas vezes com a pergunta “Como você se sente hoje?” ou uma cena concreta do dia a dia. Consola primeiro. Depois, quando o texto pedir, confronta com amor. Termina numa frase curta de descanso.
4. **Oração** (3 parágrafos curtos): reconhecer quem Deus é, confessar com honestidade, pedir e agradecer. Pode ter um espaço para o leitor completar entre colchetes, em itálico.
5. **Para praticar hoje**: um exercício concreto, de 5 a 15 minutos, em 3 ou 4 passos numerados, com o verbo em negrito no início de cada passo.
6. **Para o pequeno grupo**: uma pergunta aberta que ligue o texto à vida, e uma sugestão curta de oração em grupo.
7. **Para se aprofundar** (250 a 400 palavras): contexto, quem escreveu, para quem, e o sentido das palavras-chave, em blocos que começam com um título curto em negrito. Abre com a frase: “Esta parte é para quem quer entender melhor o texto de hoje. Se você está cansado, pode deixá-la para outro dia.” (pode variar levemente).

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
- Cite poucos versículos por dia (em geral de 1 a 4). Para passagens longas, cite o trecho central e indique o restante em “Leia também…”.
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
