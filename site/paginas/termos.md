# Termos explicados

Os termos de Engenharia de Software que aparecem nas regras, no checklist e na verificação, explicados para quem
não é da área.

## Versionamento

| Termo | O que é | Exemplo no LARA |
|---|---|---|
| **Git** | programa que guarda o histórico de cada mudança nos arquivos, como um "desfazer" infinito e com nome | voltar o código para a versão da defesa |
| **GitHub** | site que hospeda repositórios Git e permite trabalhar em equipe | [github.com/lara-unb](https://github.com/lara-unb) |
| **Repositório** | a pasta do projeto com todo o histórico | `projeto-leitor-imu` |
| **Commit** | uma mudança gravada, com mensagem dizendo o que mudou | `fix: taxa de amostragem estava em 50 Hz` |
| **Branch** | linha de trabalho separada, para mexer sem afetar a principal | `ajuste-filtro` |
| **Main** | a *branch* principal, a versão que todo mundo recebe | — |
| **Pull request (PR)** | pedido para juntar uma *branch* na `main`; é onde a verificação roda e alguém pode revisar | — |
| **Merge** | juntar o PR na `main` | botão *Merge pull request* |
| **Fork** | cópia de um repositório na sua conta | contribuir com um projeto de fora do LARA |
| **Clone** | baixar o repositório para o computador | `git clone https://github.com/lara-unb/...` |
| **Release** | uma versão marcada e nomeada | `v1.0.0`, a da defesa |
| **Conventional Commits** | padrão de mensagem `tipo: o que mudou` | `docs: instalação no Linux` |
| **SemVer** | numeração de versão `maior.menor.correção` | `1.2.0` → `1.2.1` só correção |

## Documentação

| Termo | O que é |
|---|---|
| **README** | a página de entrada do projeto: o que é, como instalar, como rodar |
| **Docstring** | texto logo abaixo de uma função Python explicando o que ela faz, o que recebe e o que devolve |
| **Doxygen** | o equivalente da docstring em C/C++, num comentário `/** ... */` acima da função |
| **CHANGELOG** | arquivo com o que mudou em cada versão |
| **LICENSE** | arquivo que diz quem pode usar o código e como; sem ele, ninguém pode reutilizar legalmente |
| **CITATION.cff** | arquivo que diz como citar o repositório num artigo; o GitHub mostra o botão *Cite this repository* |
| **ADR** | registro curto de uma decisão técnica: contexto, alternativas, escolha e consequência |
| **Issue** | um assunto aberto no repositório: defeito, dúvida ou ideia |

## Qualidade e automação

| Termo | O que é |
|---|---|
| **Integração contínua (CI)** | conferência automática que roda a cada mudança enviada; no LARA é a **Qualidade LARA** |
| **GitHub Actions** | o serviço do GitHub que roda a CI |
| **Workflow** | o arquivo que diz o que a CI faz (fica em `.github/workflows/`) |
| **Checklist** | as 17 perguntas de sim ou não que dizem se o repositório está pronto |
| **Linter** | programa que aponta erros e descuidos no código sem rodar ele (pylint, flake8, cppcheck) |
| **PEP 8** | o guia de estilo oficial do Python |
| **Teste automatizado** | código que confere se outro código faz o que deveria |
| **Regra do escoteiro** | deixar o que você tocou melhor do que encontrou; a verificação só cobra o código novo ou mexido |
| **Proteção da branch** | regra que impede apagar a `main` ou mandar mudança direto nela sem PR |
| **Template** | repositório modelo; o botão *Use this template* cria um repositório novo já com tudo |
| **Topics** | etiquetas do repositório (`ros2`, `imu`) que ajudam a encontrá-lo |
| **Scorecard** | nota de boas práticas de segurança dada pela OpenSSF |
| **Segredo** | senha, token ou chave que nunca deve ir para o repositório |

## Gerência de configuração

**Gerência de Configuração de Software** é o nome da área que cuida de tudo isso: saber o que existe, em que versão,
quem mudou, por quê, e conseguir reproduzir qualquer versão depois. É o que permite que um projeto do laboratório
sobreviva à saída de quem o fez.
