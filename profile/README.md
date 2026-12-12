<p align="center">
  <img src="https://raw.githubusercontent.com/lara-unb/.github/main/profile/banner.svg" alt="LARA — Laboratório de Automação e Robótica da UnB" width="100%">
</p>

<p align="center">
  <a href="https://lara-unb.github.io/"><img alt="Guia do LARA" src="https://img.shields.io/badge/guia-passo%20a%20passo-007aa5?style=for-the-badge"></a>
  <a href="https://github.com/lara-unb/.github/blob/main/CHECKLIST.md"><img alt="Checklist" src="https://img.shields.io/badge/checklist-17%20itens-0b2a4a?style=for-the-badge"></a>
  <a href="https://github.com/lara-unb/.github/blob/main/POLITICA.md"><img alt="Política dos repositórios" src="https://img.shields.io/badge/pol%C3%ADtica-13%20regras-0b2a4a?style=for-the-badge"></a>
</p>

<img align="right" width="170" src="https://raw.githubusercontent.com/lara-unb/.github/main/profile/nao.jpg" alt="Robô humanoide NAO na estante do LARA">

O **LARA** é o Laboratório de Automação e Robótica da Universidade de Brasília. Aqui ficam os códigos, tutoriais e
trabalhos dos nossos projetos de robótica, automação, controle e engenharia de reabilitação.

> Cada repositório deve permitir que **outra pessoa**, no semestre seguinte ou anos depois, entenda o projeto, rode e
> continue o trabalho. As regras existem só para isso.

<sub>Na foto, um dos robôs humanoides NAO do laboratório.</sub>

<br clear="right">

<p align="center">
  <a href="https://lara-unb.github.io/"><img src="https://raw.githubusercontent.com/lara-unb/.github/main/profile/guia.svg" alt="Guia do LARA em lara-unb.github.io: passo a passo com imagens, mensagens prontas para a IA e as regras explicadas. Clique para abrir." width="100%"></a>
</p>

## Publicar um projeto em 5 passos

1. **Crie a partir do [modelo](https://github.com/lara-unb/modelo-repositorio)**: *Use this template* → *Create a new
   repository*. Em *Owner* escolha `lara-unb`, comece o nome pelo tipo (veja abaixo) e deixe **Public**: ao trocar o
   *Owner*, o GitHub muda para *Private* sozinho.
2. **Envie o código numa branch**: *Add file* → *Upload files* e arraste **o que está dentro** da pasta do projeto, não
   a pasta de fora. Embaixo, escolha a segunda opção, *Create a new branch...*, e clique em *Propose changes*. Na tela
   seguinte, responda em uma linha as perguntas do texto, se souber, e clique em *Create pull request*. A `main` só
   recebe mudanças por *pull request*.
3. **Leia o aviso no pull request**: em um ou dois minutos a verificação comenta o que falta, com links que já abrem
   o arquivo certo na sua branch.
4. **Documente com a IA**: o README do modelo já traz os títulos e um `[PREENCHER]` embaixo de cada um. Copie a
   [mensagem pronta do README](https://lara-unb.github.io/prompts/readme/) ou a
   [de explicar o código](https://lara-unb.github.io/prompts/comentarios/), cole na IA junto com o README e o código, e
   copie a resposta pelo **botão do bloco de código**.
5. **Junte quando ficar verde**: *Merge pull request* → *Confirm merge*.

O passo a passo com imagens está no [guia do LARA](https://lara-unb.github.io/comecar/publicar/).

| Também quero… | Vá para |
|---|---|
| Começar do zero no GitHub e no laboratório | [Sou novo no LARA](https://lara-unb.github.io/comecar/novo/) |
| Achar, entender e rodar o projeto de quem saiu | [Continuar um projeto](https://lara-unb.github.io/comecar/continuar/) |
| Saber se o meu repositório está pronto | [checklist de 17 itens](https://github.com/lara-unb/.github/blob/main/CHECKLIST.md) |
| Entender as regras e o porquê de cada uma | [política dos repositórios](https://github.com/lara-unb/.github/blob/main/POLITICA.md) |
| Ligar a verificação num repositório que já existe | [como ativar a verificação](https://github.com/lara-unb/.github/blob/main/CONTRIBUTING.md#verificação-automática) |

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

**80 repositórios** · 24 com mudanças no último ano · atualizado em 12/12/2026

### Ativos no último ano

| Repositório | O que é | Área | Qualidade | Última mudança |
|---|---|---|---|---|
| [modelo-repositorio](https://github.com/lara-unb/modelo-repositorio) | Modelo de repositório do LARA: README, licença, .gitignore, CHANGELOG, citação e verificação automática… | Laboratório e documentos | [![Qualidade](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml) | 2026-12-12 |
| [gh-example](https://github.com/lara-unb/gh-example) | Controla um braço robótico de 4 servos em Python: você informa um ponto (x, y, z) e ele calcula os ângulos… | Outros | [![Qualidade](https://github.com/lara-unb/gh-example/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/gh-example/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-claude-firmware](https://github.com/lara-unb/teste-claude-firmware) | Teste: firmware ESP32 que lê um sensor analógico e manda a média pela serial | Outros | [![Qualidade](https://github.com/lara-unb/teste-claude-firmware/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-firmware/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-leitor-imu](https://github.com/lara-unb/projeto-leitor-imu) | Leitura e gravação de ângulos de uma IMU pela porta serial. | Outros | [![Qualidade](https://github.com/lara-unb/projeto-leitor-imu/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-leitor-imu/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-array](https://github.com/lara-unb/projeto-array) | código em c que percorre uma array | Outros | [![Qualidade](https://github.com/lara-unb/projeto-array/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-array/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-teste](https://github.com/lara-unb/projeto-teste) | teste para validação de tutorial | Outros | [![Qualidade](https://github.com/lara-unb/projeto-teste/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-teste/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-tutorial](https://github.com/lara-unb/teste-tutorial) | teste tutorial | Outros | [![Qualidade](https://github.com/lara-unb/teste-tutorial/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-tutorial/actions/workflows/qualidade.yml) | 2026-12-12 |
| [trabalho-fse](https://github.com/lara-unb/trabalho-fse) | Repositorio dedicado ao trabalho final de fse. | Outros | [![Qualidade](https://github.com/lara-unb/trabalho-fse/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/trabalho-fse/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-claude-chamador-antigo](https://github.com/lara-unb/teste-claude-chamador-antigo) | Teste: verificação com o chamador antigo, sem permissão de comentar | Outros | [![Qualidade](https://github.com/lara-unb/teste-claude-chamador-antigo/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-chamador-antigo/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-claude-leitor-imu](https://github.com/lara-unb/teste-claude-leitor-imu) | Leitura e gravação de ângulos de uma IMU pela porta serial | Outros | [![Qualidade](https://github.com/lara-unb/teste-claude-leitor-imu/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-leitor-imu/actions/workflows/qualidade.yml) | 2026-12-12 |
| [imu_yostlab_basics](https://github.com/lara-unb/imu_yostlab_basics) | Biblioteca e guia básico para utilizar o IMU. | Movimento humano e sensores | — | 2026-12-11 |
| [tutorial_documentacao_imu](https://github.com/lara-unb/tutorial_documentacao_imu) | _sem descrição_ | Movimento humano e sensores | — | 2026-12-11 |
| [lara-unb.github.io](https://github.com/lara-unb/lara-unb.github.io) | Site do LARA (UnB): como trabalhar com código e repositórios no laboratório | Laboratório e documentos | — | 2026-12-11 |
| [Edubot_2026](https://github.com/lara-unb/Edubot_2026) | _sem descrição_ | Ensino | — | 2026-12-10 |
| [imu-clinical-bottlenecks](https://github.com/lara-unb/imu-clinical-bottlenecks) | Materiais complementares de uma revisão narrativa sobre os gargalos que limitam a confiança clínica de… | Movimento humano e sensores | — | 2026-11-25 |
| [ros-mcp-UR3-antigravity](https://github.com/lara-unb/ros-mcp-UR3-antigravity) | _sem descrição_ | Manipuladores | — | 2026-11-19 |
| [bayesianfiltering-cpp](https://github.com/lara-unb/bayesianfiltering-cpp) | C++ Bayesian filtering library | Bibliotecas e ferramentas | — | 2026-10-06 |
| [OpenSense](https://github.com/lara-unb/OpenSense) | LARA's repository for studies in markerless mocap using IMUs processed in OpenSense | Movimento humano e sensores | — | 2026-08-19 |
| [ur3-mujoco-warp-drl-pushing](https://github.com/lara-unb/ur3-mujoco-warp-drl-pushing) | _sem descrição_ | Manipuladores | — | 2026-07-21 |
| [Kyle_XY_Jesse_XX](https://github.com/lara-unb/Kyle_XY_Jesse_XX) | Plataformas de manipuladores móveis dotados de placa x86 embarcado e wifi, em tração diferencial, com… | Robótica móvel e cooperativa | — | 2026-07-15 |
| [Hasomed-training](https://github.com/lara-unb/Hasomed-training) | Treinamento para uso dos dispositivos Hasomed - documentação, manuais e scripts | Reabilitação e Projeto EMA | — | 2026-04-15 |
| [Tutorial-OpenSim-MOCO](https://github.com/lara-unb/Tutorial-OpenSim-MOCO) | _sem descrição_ | Movimento humano e sensores | — | 2026-03-23 |
| [multi-camera-ros](https://github.com/lara-unb/multi-camera-ros) | Catkin workspace for multiple cameras localisation system with aruco package | Robótica móvel e cooperativa | — | 2026-03-09 |
| [ros-hpe-onnx](https://github.com/lara-unb/ros-hpe-onnx) | Estimacao de pose humana com modelo yolo-pose em onnxruntime para integracao com kinects e ros2 | Movimento humano e sensores | — | 2026-02-09 |

Todos os repositórios, inclusive os parados: [lista completa](https://github.com/orgs/lara-unb/repositories).

## Participe

Encontrou um problema ou tem uma ideia? Abra uma *issue* no repositório do projeto. Os modelos já perguntam o que
precisamos saber. Para dúvidas gerais, fale com o responsável indicado no README do projeto.
