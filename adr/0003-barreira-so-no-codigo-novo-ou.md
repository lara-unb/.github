# 0003 — Barreira só no código novo ou alterado

- **Data:** 2026-12-03
- **Situação:** aceita

## Contexto

Exigir documentação e qualidade no projeto inteiro faria todo repositório antigo ficar vermelho no primeiro pull request, e ninguém conseguiria corrigir um detalhe sem documentar anos de código.

## Alternativas

1. Bloquear o repositório inteiro: rigor máximo, mas trava todo mundo e incentiva desligar a verificação.
2. Só informar, sem bloquear: nada trava, mas nada muda.
3. Bloquear o que é novo ou foi mexido no pull request (clean as you code, do SonarQube; regra do escoteiro).

## Decisão

A verificação compara com a base do pull request e barra função, classe ou arquivo novo ou alterado sem explicação, e erro grave do cppcheck em linha nova. O código antigo intocado só é medido.

## Evidência

Testes na organização de teste: barrou a função alterada e a nova; não barrou a função antiga intocada (exemplo-sensor, PR #2; exemplo-ros1, PR #1). No formulário do LARA (10 respostas), "regras demais me fariam deixar de usar o GitHub do LARA" dividiu: 3 concordam, 3 ficaram neutros e 4 discordam.

## Consequências

A qualidade sobe aos poucos, onde as pessoas mexem. O código antigo pode continuar ruim por muito tempo se ninguém tocar nele.
