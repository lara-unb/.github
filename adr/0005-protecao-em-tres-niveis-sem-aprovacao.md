# 0005 — Proteção em três níveis, sem aprovação obrigatória no básico

- **Data:** 2026-12-03
- **Situação:** aceita

## Contexto

O plano gratuito do GitHub não permite uma regra única para a organização; a proteção precisa ser aplicada em cada repositório. E 11 de 18 repositórios ativos têm um só autor: exigir aprovação de outra pessoa travaria quem trabalha sozinho.

## Alternativas

1. Exigir uma aprovação em todos: padrão da indústria, mas trava o aluno sozinho.
2. Não proteger: nada trava, mas a main recebe qualquer coisa.
3. Três níveis: mínimo (não apaga a main nem reescreve o histórico), básico (pull request aprovado pela verificação, o próprio autor junta) e equipe (mais uma aprovação, por topic).

## Decisão

Três níveis, aplicados pela ferramenta `protecao.py`, com exceção de administrador para emergências.

## Evidência

Formulário do LARA (10 respostas): 9 de 10 concordam que a verificação que mostra o que falta ajudaria, e 8 de 10 concordam que esperar a revisão de outra pessoa atrasaria o trabalho. Na organização de teste, o envio direto na main foi recusado e o autor juntou o próprio PR depois da aprovação da verificação.

## Consequências

Quem trabalha sozinho não depende de ninguém. A revisão por outra pessoa, que espalha o conhecimento, fica só nos repositórios de equipe.
