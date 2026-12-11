# 0001 — Política e arquivos padrão num repositório .github

- **Data:** 2026-11-25
- **Situação:** aceita

## Contexto

O LARA tem dezenas de repositórios, criados por alunos diferentes ao longo de dez anos, e nenhum documento comum. Mexer em cada repositório para acrescentar guia de contribuição, conduta e modelos de issue seria lento e dependeria de cada responsável.

## Alternativas

1. Copiar os arquivos para cada repositório: controle total, mas 80 intervenções e 80 cópias para manter.
2. Um site separado com as regras: bonito, mas longe de onde o aluno trabalha e sem efeito no GitHub.
3. Um repositório `.github` na organização: o GitHub usa os arquivos dele como padrão em todo repositório que não tiver o seu.

## Decisão

Repositório `lara-unb/.github`, com política, checklist, arquivos padrão, modelos, verificação reutilizável, prompts, validades e a fonte do site.

## Evidência

Na organização de teste, a cópia do `imu_yostlab_basics` subiu de 43% para 71% no checklist só com os arquivos herdados, sem nenhuma mudança no repositório. Referência: documentação do GitHub sobre arquivos de saúde da comunidade.

## Consequências

Uma mudança na política vale para todos de uma vez. Em troca, quem quiser algo diferente precisa criar o arquivo no próprio repositório, e o arquivo dele passa a valer no lugar do padrão.
