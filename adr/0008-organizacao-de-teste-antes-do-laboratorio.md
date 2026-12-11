# 0008 — Organização de teste antes do laboratório

- **Data:** 2026-12-01
- **Situação:** aceita

## Contexto

Errar na organização do laboratório afetaria o trabalho de dezenas de pessoas, e a permissão de administrador só veio no fim do trabalho.

## Alternativas

1. Aplicar direto no lara-unb: mais rápido, mas os defeitos chegariam às pessoas.
2. Montar e testar tudo numa organização gratuita própria (Lara-UnB-Staging) e só depois aplicar.

## Decisão

Organização de teste, com repositórios de exemplo para cada caso (sensor Python, firmware, ROS 1) e uma cópia de um repositório real.

## Evidência

Treze defeitos encontrados na organização de teste antes de chegar ao laboratório; mais um (robôs gravando ao mesmo tempo) apareceu na aplicação e foi corrigido no mesmo dia.

## Consequências

Homologar antes de produção custa uma cópia a mais para manter; as mudanças passam primeiro pela organização de teste.
