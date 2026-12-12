# 0012 — Proteção de repositório novo por robô agendado

- **Data:** 2026-12-12
- **Situação:** aceita

## Contexto

A regra de proteção é por repositório no plano gratuito, e quem cria um repositório a partir do modelo não leva a regra do modelo. No teste com alunos (11/12), nenhum dos quatro repositórios novos tinha proteção: três gravaram direto na main e dois juntaram pull request com a verificação vermelha.

## Alternativas

1. Pedir ao aluno que rode a ferramenta de proteção: depende da memória de cada um e de permissão de administrador.
2. Plano pago, com regra para a organização inteira: custo recorrente.
3. Robô agendado no `.github` que aplica o nível básico em todo repositório público novo.

## Decisão

Fluxo `protecao.yml`, a cada 15 minutos para os repositórios criados nas últimas 48 horas e uma vez por semana para todos, com o `protecao.py`. Usa um token de dono da organização guardado como segredo `LARA_PROTECAO_TOKEN`; sem o token, só avisa.

## Evidência

Na simulação de 12/12, o repositório criado do modelo recebeu o nível básico; o repositório privado e os anteriores à janela ficaram de fora, como previsto. Dono da organização continua podendo passar por cima da regra (decisão 0005).

## Consequências

Um repositório novo fica até 15 minutos sem proteção. O token vence em um ano e está na lista de validades.
