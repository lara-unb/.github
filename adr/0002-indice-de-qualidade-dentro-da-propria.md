# 0002 — Índice de qualidade dentro da própria verificação

- **Data:** 2026-12-01
- **Situação:** aceita

## Contexto

A banca pediu "gerência de configuração e um CI que mostre o índice de qualidade". Serviços como SonarQube Cloud e Codacy dão notas prontas, mas exigem conta, instalação por um dono da organização e dependem de um serviço externo.

## Alternativas

1. SonarQube Cloud como barreira: nota conhecida, mas precisa de app instalado e conta; se o serviço mudar de regra, a barreira quebra.
2. Ferramentas livres rodando na verificação (pylint, flake8, cppcheck, contagem de docstrings) e o Qlty como complemento, que não bloqueia.

## Decisão

As ferramentas livres rodam dentro do workflow Qualidade LARA e produzem a nota e o resumo em português. O Qlty entra só como informação.

## Evidência

Linha de base de 01/12/2026 medida com essas ferramentas nos repositórios do lara-unb; mediana de 6% das funções Python e 0% das C/C++ explicadas.

## Consequências

Nenhuma conta, custo ou dependência para bloquear. A nota é menos conhecida do que a do SonarQube, e as versões das ferramentas entram na lista de validades.
