# 0004 — Padrão de comentários: Google/PEP 257 e Doxygen

- **Data:** 2026-12-01
- **Situação:** aceita

## Contexto

Quem continua um projeto do laboratório não pode perguntar a quem saiu. A regra de código explicado precisa de um formato que as ferramentas reconheçam.

## Alternativas

1. Comentários livres: fácil, mas nada confere.
2. Docstring no estilo Google (PEP 257) em Python e Doxygen em C/C++: os padrões mais difundidos de cada linguagem, que geram manual automático.

## Decisão

Google/PEP 257 em Python e Doxygen em C/C++, com exemplos no guia de contribuição e um prompt testado que escreve os comentários.

## Evidência

PEP 257, Google Python Style Guide 3.8, manual do Doxygen; prompt de comentários testado em dois modelos de IA.

## Consequências

As ferramentas conferem e o manual do código pode ser gerado. Em troca, todo arquivo e função novos levam uma explicação curta.
