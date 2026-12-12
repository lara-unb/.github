# 0011 — O que pedir à IA em lista, sem prompt pronto

- **Data:** 2026-12-12
- **Situação:** substituída pela [0013](0013-readme-de-topicos-e-mensagem-pronta-curta.md); substituía os prompts prontos de 03/12

## Contexto

Os alunos usam assistentes de IA para escrever o README e explicar o código. Em 03/12 foram publicados dois prompts prontos, testados só com modelos Claude. No teste com cinco alunos (11/12), a documentação gerada com eles chegou quebrada ao GitHub, e quem aplicou o teste relatou que pedir do próprio jeito saía melhor: cada pessoa fala com a IA de um jeito.

## Alternativas

1. Manter o prompt pronto: o conteúdo funciona, mas o texto longo é colado sem ler e a cópia perde a formatação.
2. Deixar o pedido livre: cada um pede como quiser, sem orientação.
3. Lista curta, em ordem de importância, do que a mensagem precisa dizer, escrita pelo aluno com as palavras dele, mais o jeito de copiar a resposta.

## Decisão

Lista do que pedir (`prompts/README.md` e `prompts/comentarios.md`), com o pedido de devolver a resposta num bloco de código de quatro crases, copiada pelo botão do bloco, e o marcador `[PREENCHER]` para o que faltar.

## Evidência

Teste de 12/12 com ChatGPT e Gemini, copiando pelo botão da própria IA. README: lista 100%, prompt pronto 75%, pedido livre 52%. Explicação do código: lista 100%, pedido livre 35% (o ChatGPT corrigiu o código sem avisar e nenhuma IA usou o formato do LARA). O botão de copiar a resposta inteira entrega texto sem formatação; o bloco de três crases termina no primeiro comando do README; `<<preencher>>` some na resposta formatada.

## Consequências

O aluno precisa escrever a mensagem, o que leva um minuto a mais e funciona com qualquer IA. Os testes precisam ser repetidos quando os alunos passarem a usar outra IA (lista de validades).
