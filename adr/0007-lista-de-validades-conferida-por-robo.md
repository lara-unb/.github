# 0007 — Lista de validades conferida por robô

- **Data:** 2026-12-03
- **Situação:** aceita

## Contexto

O sistema usa versões de Python, ações do GitHub, ferramentas e um tema de site que vencem. A equipe do laboratório muda todo ano; ninguém vai lembrar das datas.

## Alternativas

1. Documento com as datas: depende de alguém ler.
2. Arquivo `validades.yml` e um robô mensal que abre uma issue quando algo vence em menos de 120 dias.

## Decisão

`validades.yml` com 20 itens, robô mensal e passo a passo em MANUTENCAO.md.

## Evidência

Na organização de teste, o robô listou repositórios sem proteção e o repositório sem verificação. No lara-unb, a primeira execução abriu a issue de renovação em 11/12/2026.

## Consequências

O sistema avisa antes de quebrar. A lista precisa ser atualizada quando entra uma ferramenta nova.
