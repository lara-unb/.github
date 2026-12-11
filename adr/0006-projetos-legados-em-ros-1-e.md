# 0006 — Projetos legados em ROS 1 e Python 2 permitidos

- **Data:** 2026-12-03
- **Situação:** aceita

## Contexto

28 repositórios do LARA usam ROS 1, que perdeu o suporte em maio de 2025, e há código em Python 2. Às vezes o estudo depende de um driver que só existe na versão antiga.

## Alternativas

1. Proibir: força a migração, mas inviabiliza estudos que dependem do equipamento.
2. Permitir com o ambiente declarado e as mesmas verificações.

## Decisão

Permitido, desde que o README diga a versão e o motivo (item 15 do checklist, obrigatório nesse caso). O workflow ROS LARA compila e testa em ROS 1, e os arquivos Python 2 são conferidos num contêiner Python 2.7.

## Evidência

exemplo-ros1 na organização de teste: checklist 100%, compilação e 3 testes com 0 erros em ROS Noetic, função nova sem docstring barrada na linha.

## Consequências

O laboratório não perde projetos que dependem do legado. O custo é manter o contêiner e a data de ciência na lista de validades.
