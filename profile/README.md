<p align="center">
  <img src="https://raw.githubusercontent.com/lara-unb/.github/main/profile/banner.svg" alt="LARA — Laboratório de Automação e Robótica da UnB" width="100%">
</p>

<p align="center">
  <a href="https://lara-unb.github.io/"><img alt="Guia do LARA" src="https://img.shields.io/badge/guia-passo%20a%20passo-007aa5?style=for-the-badge"></a>
  <a href="https://github.com/lara-unb/.github/blob/main/CHECKLIST.md"><img alt="Checklist" src="https://img.shields.io/badge/checklist-17%20itens-0b2a4a?style=for-the-badge"></a>
  <a href="https://github.com/lara-unb/.github/blob/main/POLITICA.md"><img alt="Política dos repositórios" src="https://img.shields.io/badge/pol%C3%ADtica-13%20regras-0b2a4a?style=for-the-badge"></a>
</p>

<img align="right" width="170" src="https://raw.githubusercontent.com/lara-unb/.github/main/profile/nao.jpg" alt="Robô humanoide NAO acenando">

O **LARA** é o Laboratório de Automação e Robótica da Universidade de Brasília. Aqui ficam os códigos, tutoriais e
trabalhos dos nossos projetos de robótica, automação, controle e engenharia de reabilitação.

> Cada repositório deve permitir que **outra pessoa**, no semestre seguinte ou anos depois, entenda o projeto, rode e
> continue o trabalho. As regras existem só para isso.

<sub>Na foto, o robô humanoide NAO, o mesmo modelo usado no laboratório. Foto: Anonimski, Wikimedia Commons, domínio
público (CC0).</sub>

## Publicar um projeto em 5 passos

1. **Crie a partir do [modelo](https://github.com/lara-unb/modelo-repositorio)**: *Use this template* → *Create a new
   repository*. Em *Owner* escolha `lara-unb`, comece o nome pelo tipo (veja abaixo) e deixe **Public**: ao trocar o
   *Owner*, o GitHub muda para *Private* sozinho.
2. **Envie o código numa branch**: *Add file* → *Upload files*, marque *Create a new branch* e clique em *Create pull
   request*. A `main` só recebe mudanças por *pull request*.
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

**79 repositórios** · 23 com mudanças no último ano · atualizado em 12/12/2026

### Ativos no último ano

| Repositório | O que é | Área | Qualidade | Última mudança |
|---|---|---|---|---|
| [modelo-repositorio](https://github.com/lara-unb/modelo-repositorio) | Modelo de repositório do LARA: README, licença, .gitignore, CHANGELOG, citação e verificação automática… | Laboratório e documentos | [![Qualidade](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml) | 2026-12-12 |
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

### Todos, por área

<details><summary><b>Reabilitação e Projeto EMA</b> · 19 repositórios, 1 ativo</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [Hasomed-training](https://github.com/lara-unb/Hasomed-training) | Treinamento para uso dos dispositivos Hasomed - documentação, manuais e scripts | — | 2026-04-15 |
| [ema_motion_analysis](https://github.com/lara-unb/ema_motion_analysis) | General human motion analysis demonstration | — | 2023-11-07 |
| [VR_velocity](https://github.com/lara-unb/VR_velocity) | _sem descrição_ | — | 2023-02-07 |
| [ema_common_msgs](https://github.com/lara-unb/ema_common_msgs) | Repository to hold ROS msgs for EMA project | — | 2022-11-21 |
| [hasomed_rehastim_stimulator](https://github.com/lara-unb/hasomed_rehastim_stimulator) | _sem descrição_ | — | 2022-11-21 |
| [ema_fes_cycling](https://github.com/lara-unb/ema_fes_cycling) | EMA FES Cycling - rehabilitation technology to make cycling a reality for people with motor disabilities… | — | 2022-11-21 |
| [ema_motion_analysis_imu](https://github.com/lara-unb/ema_motion_analysis_imu) | _sem descrição_ | — | 2021-12-21 |
| [ema_stim_matrix](https://github.com/lara-unb/ema_stim_matrix) | _sem descrição_ | — | 2020-09-08 |
| [sram_powertap_pedals](https://github.com/lara-unb/sram_powertap_pedals) | _sem descrição_ | — | 2020-07-21 |
| [miguelabs_forcesensor](https://github.com/lara-unb/miguelabs_forcesensor) | _sem descrição_ | — | 2020-06-29 |
| [ema_fes_rowing](https://github.com/lara-unb/ema_fes_rowing) | Softwares in python and arduino(C++) for the control of FES rowing | — | 2020-02-04 |
| [ema_button](https://github.com/lara-unb/ema_button) | Implementação de botão no Raspberry | — | 2019-11-15 |
| [ema_vr_rehab](https://github.com/lara-unb/ema_vr_rehab) | Unreal Engine virtual reality project to aid rehab pacient | — | 2019-11-06 |
| [Estimulema](https://github.com/lara-unb/Estimulema) | Firmware and GUI for Estimulema | — | 2019-08-27 |
| [ema_emg_simulink](https://github.com/lara-unb/ema_emg_simulink) | _sem descrição_ | — | 2019-08-15 |
| [ema_controllers](https://github.com/lara-unb/ema_controllers) | _sem descrição_ | — | 2019-07-16 |
| [ema_supervisor](https://github.com/lara-unb/ema_supervisor) | _sem descrição_ | — | 2018-05-25 |
| [ema_fes_walking](https://github.com/lara-unb/ema_fes_walking) | _sem descrição_ | — | 2018-04-10 |
| [ema_ui](https://github.com/lara-unb/ema_ui) | _sem descrição_ | — | 2018-03-19 |

</details>

<details><summary><b>Movimento humano e sensores</b> · 9 repositórios, 6 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [imu_yostlab_basics](https://github.com/lara-unb/imu_yostlab_basics) | Biblioteca e guia básico para utilizar o IMU. | — | 2026-12-11 |
| [tutorial_documentacao_imu](https://github.com/lara-unb/tutorial_documentacao_imu) | _sem descrição_ | — | 2026-12-11 |
| [imu-clinical-bottlenecks](https://github.com/lara-unb/imu-clinical-bottlenecks) | Materiais complementares de uma revisão narrativa sobre os gargalos que limitam a confiança clínica de… | — | 2026-11-25 |
| [OpenSense](https://github.com/lara-unb/OpenSense) | LARA's repository for studies in markerless mocap using IMUs processed in OpenSense | — | 2026-08-19 |
| [Tutorial-OpenSim-MOCO](https://github.com/lara-unb/Tutorial-OpenSim-MOCO) | _sem descrição_ | — | 2026-03-23 |
| [ros-hpe-onnx](https://github.com/lara-unb/ros-hpe-onnx) | Estimacao de pose humana com modelo yolo-pose em onnxruntime para integracao com kinects e ros2 | — | 2026-02-09 |
| [yostlabs_3space_imu](https://github.com/lara-unb/yostlabs_3space_imu) | _sem descrição_ | — | 2022-11-21 |
| [openpose](https://github.com/lara-unb/openpose) | Cópia local do trabalho realizado pela Carnegie Mellon University - OpenPose | — | 2018-02-26 |
| [sensors](https://github.com/lara-unb/sensors) | Drivers for LARA sensors | — | 2013-04-12 |

</details>

<details><summary><b>Robótica médica</b> · 2 repositórios, 0 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [NeedleSteering](https://github.com/lara-unb/NeedleSteering) | Projeto Needle Steering | — | 2025-09-23 |
| [APIs-NDI-Digital](https://github.com/lara-unb/APIs-NDI-Digital) | APIs for NDI Digital Systems (Polaris and Aurora) | — | 2016-04-21 |

</details>

<details><summary><b>Robótica móvel e cooperativa</b> · 11 repositórios, 2 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [Kyle_XY_Jesse_XX](https://github.com/lara-unb/Kyle_XY_Jesse_XX) | Plataformas de manipuladores móveis dotados de placa x86 embarcado e wifi, em tração diferencial, com… | — | 2026-07-15 |
| [multi-camera-ros](https://github.com/lara-unb/multi-camera-ros) | Catkin workspace for multiple cameras localisation system with aruco package | — | 2026-03-09 |
| [amora](https://github.com/lara-unb/amora) | The Autonomous Mobile Robot Algorithms (AMORA) project aims to enable our Pioneer 3 robots to perform… | — | 2021-11-15 |
| [cooperative](https://github.com/lara-unb/cooperative) | Cooperative robotics environment | — | 2021-07-26 |
| [CoopRobo-pt](https://github.com/lara-unb/CoopRobo-pt) | _sem descrição_ | — | 2020-12-15 |
| [CoopRobo](https://github.com/lara-unb/CoopRobo) | _sem descrição_ | — | 2020-08-05 |
| [gnss-iot-server](https://github.com/lara-unb/gnss-iot-server) | _sem descrição_ | — | 2020-03-07 |
| [aramis](https://github.com/lara-unb/aramis) | Pioneer 3DX | — | 2020-03-04 |
| [porthos](https://github.com/lara-unb/porthos) | Pioneer 3AT | — | 2019-09-09 |
| [athos](https://github.com/lara-unb/athos) | _sem descrição_ | — | 2019-09-09 |
| [guide_robot](https://github.com/lara-unb/guide_robot) | Framework to LARA's guide robot | — | 2015-03-16 |

</details>

<details><summary><b>Manipuladores</b> · 6 repositórios, 2 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [ros-mcp-UR3-antigravity](https://github.com/lara-unb/ros-mcp-UR3-antigravity) | _sem descrição_ | — | 2026-11-19 |
| [ur3-mujoco-warp-drl-pushing](https://github.com/lara-unb/ur3-mujoco-warp-drl-pushing) | _sem descrição_ | — | 2026-07-21 |
| [catkin_ur3_ws](https://github.com/lara-unb/catkin_ur3_ws) | catkin_ur3_ws | — | 2021-11-17 |
| [LibCyton](https://github.com/lara-unb/LibCyton) | _sem descrição_ | — | 2017-10-11 |
| [Cyton-LARA](https://github.com/lara-unb/Cyton-LARA) | Manipulador Cyton LARA | — | 2017-07-10 |
| [rleg-overo](https://github.com/lara-unb/rleg-overo) | _sem descrição_ | — | 2016-09-14 |

</details>

<details><summary><b>Humanoides e competição (NAO)</b> · 7 repositórios, 0 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [UnBeatables](https://github.com/lara-unb/UnBeatables) | _sem descrição_ | — | 2025-10-14 |
| [UnBeatables-Template-CPP](https://github.com/lara-unb/UnBeatables-Template-CPP) | _sem descrição_ | — | 2025-06-12 |
| [Fundamentos_Robotica_Grupo2_NAO_Coreograph](https://github.com/lara-unb/Fundamentos_Robotica_Grupo2_NAO_Coreograph) | _sem descrição_ | — | 2023-07-12 |
| [Fundamentos_Robotica_NAO_Coreograph](https://github.com/lara-unb/Fundamentos_Robotica_NAO_Coreograph) | _sem descrição_ | — | 2023-07-10 |
| [UnBeatables_Public](https://github.com/lara-unb/UnBeatables_Public) | Repositório da equipe de competição UnBeatables, com arquivos compartilhados publicamente. | — | 2021-02-26 |
| [UnBeatables_Simulation](https://github.com/lara-unb/UnBeatables_Simulation) | Repository destined to code related to the simulation of NAO Robots by the competition team UnBeatables. | — | 2021-01-19 |
| [UnBeatables_Treinamento](https://github.com/lara-unb/UnBeatables_Treinamento) | _sem descrição_ | — | 2020-12-11 |

</details>

<details><summary><b>Ensino</b> · 6 repositórios, 1 ativo</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [Edubot_2026](https://github.com/lara-unb/Edubot_2026) | _sem descrição_ | — | 2026-12-10 |
| [Edubot](https://github.com/lara-unb/Edubot) | Educational project on robotics | — | 2025-05-26 |
| [Fundamentos_Robotica_Grupo_Sparki](https://github.com/lara-unb/Fundamentos_Robotica_Grupo_Sparki) | _sem descrição_ | — | 2023-06-09 |
| [Fundamentos_Robotica_Grupo_2_Sparki](https://github.com/lara-unb/Fundamentos_Robotica_Grupo_2_Sparki) | _sem descrição_ | — | 2023-06-06 |
| [Fundamentos_Robotica_Grupo_EDRA](https://github.com/lara-unb/Fundamentos_Robotica_Grupo_EDRA) | Repositório do grupo EDRA da disciplina de Fundamentos de Robótica. | — | 2023-05-18 |
| [dicas-programacao](https://github.com/lara-unb/dicas-programacao) | Dicas de Programação ( Apresentação ) | — | 2019-05-27 |

</details>

<details><summary><b>Bibliotecas e ferramentas</b> · 5 repositórios, 1 ativo</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [bayesianfiltering-cpp](https://github.com/lara-unb/bayesianfiltering-cpp) | C++ Bayesian filtering library | — | 2026-10-06 |
| [bluepill-STM32F103](https://github.com/lara-unb/bluepill-STM32F103) | Software development enviroment for low-cost "blue pill" STM32F103 board | — | 2019-02-19 |
| [gMatrix](https://github.com/lara-unb/gMatrix) | Biblioteca de cálculo matricial em linguagem C, com código fonte, configurável. Testada em diferentes… | — | 2018-10-13 |
| [gdatalogger](https://github.com/lara-unb/gdatalogger) | _sem descrição_ | — | 2018-07-21 |
| [utils](https://github.com/lara-unb/utils) | Useful code that is not exclusive to any other repository | — | 2015-07-21 |

</details>

<details><summary><b>Laboratório e documentos</b> · 5 repositórios, 2 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [modelo-repositorio](https://github.com/lara-unb/modelo-repositorio) | Modelo de repositório do LARA: README, licença, .gitignore, CHANGELOG, citação e verificação automática… | [![Qualidade](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/modelo-repositorio/actions/workflows/qualidade.yml) | 2026-12-12 |
| [lara-unb.github.io](https://github.com/lara-unb/lara-unb.github.io) | Site do LARA (UnB): como trabalhar com código e repositórios no laboratório | — | 2026-12-11 |
| [Publications](https://github.com/lara-unb/Publications) | Repositório de Trabalhos de Graduação (TGs) dos alunos do LARA | — | 2022-05-23 |
| [Modelo-tese-dissertacao-Ene-UnB-sharelatex](https://github.com/lara-unb/Modelo-tese-dissertacao-Ene-UnB-sharelatex) | This repo contains the latex files for the UnB-FT dissertation model. | — | 2021-10-18 |
| [DOCUMENTS](https://github.com/lara-unb/DOCUMENTS) | This repository contains templates, manuals and scripts created at the Automation and Robotics Laboratory… | — | 2018-04-15 |

</details>

<details><summary><b>Outros</b> · 9 repositórios, 8 ativos</summary>

| Repositório | O que é | Qualidade | Última mudança |
|---|---|---|---|
| [teste-claude-firmware](https://github.com/lara-unb/teste-claude-firmware) | Teste: firmware ESP32 que lê um sensor analógico e manda a média pela serial | [![Qualidade](https://github.com/lara-unb/teste-claude-firmware/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-firmware/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-leitor-imu](https://github.com/lara-unb/projeto-leitor-imu) | Leitura e gravação de ângulos de uma IMU pela porta serial. | [![Qualidade](https://github.com/lara-unb/projeto-leitor-imu/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-leitor-imu/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-array](https://github.com/lara-unb/projeto-array) | código em c que percorre uma array | [![Qualidade](https://github.com/lara-unb/projeto-array/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-array/actions/workflows/qualidade.yml) | 2026-12-12 |
| [projeto-teste](https://github.com/lara-unb/projeto-teste) | teste para validação de tutorial | [![Qualidade](https://github.com/lara-unb/projeto-teste/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/projeto-teste/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-tutorial](https://github.com/lara-unb/teste-tutorial) | teste tutorial | [![Qualidade](https://github.com/lara-unb/teste-tutorial/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-tutorial/actions/workflows/qualidade.yml) | 2026-12-12 |
| [trabalho-fse](https://github.com/lara-unb/trabalho-fse) | Repositorio dedicado ao trabalho final de fse. | [![Qualidade](https://github.com/lara-unb/trabalho-fse/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/trabalho-fse/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-claude-chamador-antigo](https://github.com/lara-unb/teste-claude-chamador-antigo) | Teste: verificação com o chamador antigo, sem permissão de comentar | [![Qualidade](https://github.com/lara-unb/teste-claude-chamador-antigo/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-chamador-antigo/actions/workflows/qualidade.yml) | 2026-12-12 |
| [teste-claude-leitor-imu](https://github.com/lara-unb/teste-claude-leitor-imu) | Leitura e gravação de ângulos de uma IMU pela porta serial | [![Qualidade](https://github.com/lara-unb/teste-claude-leitor-imu/actions/workflows/qualidade.yml/badge.svg)](https://github.com/lara-unb/teste-claude-leitor-imu/actions/workflows/qualidade.yml) | 2026-12-12 |
| [Jumpo_Draft](https://github.com/lara-unb/Jumpo_Draft) | _sem descrição_ | — | 2022-12-06 |

</details>


## Participe

Encontrou um problema ou tem uma ideia? Abra uma *issue* no repositório do projeto. Os modelos já perguntam o que
precisamos saber. Para dúvidas gerais, fale com o responsável indicado no README do projeto.
