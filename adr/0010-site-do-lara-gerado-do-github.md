# 0010 — Site do LARA gerado do .github, com Material for MkDocs

- **Data:** 2026-12-05
- **Situação:** aceita

## Contexto

O site do laboratório (lara-unb.github.io) era a demonstração de um tema Jekyll, parada desde 2019. Quem chega precisa de um passo a passo com imagens, os prompts e os termos explicados, sem texto duplicado em relação à política.

## Alternativas

1. Manter o site antigo: nada a fazer, mas nada útil para quem chega.
2. Site escrito à parte: bonito, mas duplica a política e envelhece separado.
3. Site gerado a partir do lara-unb/.github: as páginas de regras são cópias automáticas dos mesmos arquivos.

## Decisão

Material for MkDocs, montado por `ferramentas/montar_site.py` e publicado pelo workflow do repositório lara-unb.github.io todo dia. O site de 2019 ficou guardado na branch e na tag `site-2019`.

## Evidência

Galeria de referências (robotology, Gazebo, Nav2, PX4, behaviortree.dev): três botões por tipo de visitante e números do laboratório na página inicial. O Material for MkDocs anunciou fim do suporte em 05/05/2027, com o Zensical como sucessor compatível.

## Consequências

Uma fonte só para o GitHub e para o site. A ferramenta tem data para migrar, registrada na lista de validades.
