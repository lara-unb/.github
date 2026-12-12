# Sobre este site

Este site é montado automaticamente a partir do repositório [lara-unb/.github](https://github.com/lara-unb/.github),
a mesma fonte da página da organização, da política e da verificação. Assim não existe texto duplicado: mudou a
regra lá, o site muda junto na próxima atualização (todo dia e a cada mudança no próprio site).

| Peça | Onde mudar |
|---|---|
| Páginas "Começar", termos e "Como pedir à IA" | `site/paginas/` em lara-unb/.github |
| Política, checklist, guia de contribuição, conduta, manutenção | os arquivos de mesmo nome na raiz de lara-unb/.github |
| O que pedir à IA (README e explicação do código) | `prompts/` em lara-unb/.github |
| Validades | `validades.yml` em lara-unb/.github |
| Montagem e publicação | `ferramentas/montar_site.py` e o workflow do repositório lara-unb.github.io |

!!! warning "Ferramenta com prazo"
    O site usa o **Material for MkDocs**, que anunciou o fim do suporte em **05/05/2027**, com o Zensical como
    sucessor compatível. A migração está na lista de [validades](validades.md), e o robô avisa com 120 dias de
    antecedência.

O site anterior do laboratório, de 2019, continua guardado na *branch* `site-2019` do repositório
[lara-unb.github.io](https://github.com/lara-unb/lara-unb.github.io).
