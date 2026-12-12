<p align="center">
  <img src="https://raw.githubusercontent.com/{{ORG}}/.github/main/profile/banner.svg" alt="LARA — Laboratório de Automação e Robótica da UnB" width="100%">
</p>

<p align="center">
  <a href="https://{{ORG}}.github.io/"><img alt="Guia do LARA" src="https://img.shields.io/badge/guia-passo%20a%20passo-007aa5?style=for-the-badge"></a>
  <a href="https://github.com/{{ORG}}/.github/blob/main/CHECKLIST.md"><img alt="Checklist" src="https://img.shields.io/badge/checklist-17%20itens-0b2a4a?style=for-the-badge"></a>
  <a href="https://github.com/{{ORG}}/.github/blob/main/POLITICA.md"><img alt="Política dos repositórios" src="https://img.shields.io/badge/pol%C3%ADtica-13%20regras-0b2a4a?style=for-the-badge"></a>
</p>

<img align="right" width="170" src="https://raw.githubusercontent.com/{{ORG}}/.github/main/profile/nao.jpg" alt="Robô humanoide NAO na estante do LARA">

O **LARA** é o Laboratório de Automação e Robótica da Universidade de Brasília. Aqui ficam os códigos, tutoriais e
trabalhos dos nossos projetos de robótica, automação, controle e engenharia de reabilitação.

> Cada repositório deve permitir que **outra pessoa**, no semestre seguinte ou anos depois, entenda o projeto, rode e
> continue o trabalho. As regras existem para isso.

<sub>Na foto, um dos robôs humanoides NAO do laboratório.</sub>

<br clear="right">
<br>

<p align="center">
  <a href="https://{{ORG}}.github.io/"><img src="https://raw.githubusercontent.com/{{ORG}}/.github/main/profile/guia.svg" alt="Guia do LARA em {{ORG}}.github.io: passo a passo com imagens, mensagens prontas para a IA e as regras explicadas. Clique para abrir." width="100%"></a>
</p>

## Publicar um projeto em 5 passos

1. **Crie a partir do [modelo](https://github.com/{{ORG}}/modelo-repositorio)**: *Use this template* → *Create a new
   repository*. Em *Owner* escolha `{{ORG}}`, comece o nome pelo tipo (veja abaixo) e deixe **Public**: ao trocar o
   *Owner*, o GitHub muda para *Private* sozinho.
2. **Envie o código numa branch**: *Add file* → *Upload files* e arraste **o que está dentro** da pasta do projeto, não
   a pasta de fora. Embaixo, escolha a segunda opção, *Create a new branch...*, e clique em *Propose changes*. Na tela
   seguinte, responda em uma linha as perguntas do texto, se souber, e clique em *Create pull request*. A `main` só
   recebe mudanças por *pull request*.
3. **Leia o aviso no pull request**: em um ou dois minutos a verificação comenta o que falta, com links que já abrem
   o arquivo certo na sua branch.
4. **Documente com a IA**: o README do modelo já traz os títulos e um `[PREENCHER]` embaixo de cada um. Copie a
   [mensagem pronta do README](https://{{ORG}}.github.io/prompts/readme/) ou a
   [de explicar o código](https://{{ORG}}.github.io/prompts/comentarios/), cole na IA junto com o README e o código, e
   copie a resposta pelo **botão do bloco de código**.
5. **Junte quando a verificação aprovar**: *Merge pull request* → *Confirm merge*.

O passo a passo com imagens está no [guia do LARA](https://{{ORG}}.github.io/comecar/publicar/).

| Também quero… | Vá para |
|---|---|
| Começar do zero no GitHub e no laboratório | [Sou novo no LARA](https://{{ORG}}.github.io/comecar/novo/) |
| Achar, entender e rodar o projeto de quem saiu | [Continuar um projeto](https://{{ORG}}.github.io/comecar/continuar/) |
| Saber se o meu repositório está pronto | [checklist de 17 itens](https://github.com/{{ORG}}/.github/blob/main/CHECKLIST.md) |
| Entender as regras e o porquê de cada uma | [política dos repositórios](https://github.com/{{ORG}}/.github/blob/main/POLITICA.md) |
| Ligar a verificação num repositório que já existe | [como ativar a verificação](https://github.com/{{ORG}}/.github/blob/main/CONTRIBUTING.md#verificação-automática) |

## Como nomeamos os repositórios

Nome em minúsculas, palavras separadas por hífen, começando pelo tipo:

| Prefixo | Para quê | Exemplo |
|---|---|---|
| `projeto-` | projeto de pesquisa ou produto | `projeto-exoesqueleto-joelho` |
| `pacote-` | biblioteca, driver ou pacote ROS reutilizável | `pacote-imu-yostlab` |
| `tutorial-` | guia passo a passo | `tutorial-kit-imu` |
| `trabalho-` | código de TCC, dissertação ou tese | `trabalho-tcc-controle-fes` |
| `artigo-` | código e dados de um artigo publicado | `artigo-icra-2026-marcha` |

## Repositórios

{{REPOSITORIOS}}

## Participe

Encontrou um problema ou tem uma ideia? Abra uma *issue* no repositório do projeto. Os modelos já perguntam o que
precisamos saber. Para dúvidas gerais, fale com o responsável indicado no README do projeto.
