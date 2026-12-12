Conferência de 12/12/2026. Passo a passo em [MANUTENCAO.md](https://github.com/lara-unb/.github/blob/main/MANUTENCAO.md).

## Pede ação

- [ ] **Python 3.10 (padrão do Ubuntu 22.04 e do ROS 2 Humble)** (laboratório, bloqueia: não): vencido há 72 dias. Já perdeu o suporte. Vai junto com a migração para Ubuntu 24.04 e ROS 2 Jazzy, que usam Python 3.12.
- [ ] **Proteção da branch principal** (sistema, bloqueia: não): 4 repositório(s) sem proteção: teste-tutorial, projeto-teste, projeto-array, projeto-leitor-imu; 70 repositório(s) em que o código entra na main sem passar pela verificação (falta ligar a Qualidade LARA): sensors, rleg-overo, amora, utils, guide_robot, ema_common_msgs, Cyton-LARA, NeedleSteering, APIs-NDI-Digital, porthos, aramis, Publications, DOCUMENTS, ema_fes_rowing, dicas-programacao, gdatalogger, ema_fes_walking, LibCyton, Kyle_XY_Jesse_XX, gMatrix, lara-unb.github.io, openpose, ema_fes_cycling, yostlabs_3space_imu, hasomed_rehastim_stimulator, ema_ui, ema_supervisor, ema_vr_rehab, Estimulema, Modelo-tese-dissertacao-Ene-UnB-sharelatex, bluepill-STM32F103, gnss-iot-server, ema_stim_matrix, miguelabs_forcesensor, ema_controllers, ema_emg_simulink, athos, CoopRobo, ema_button, sram_powertap_pedals, ema_motion_analysis_imu, CoopRobo-pt, Jumpo_Draft, UnBeatables_Public, UnBeatables_Simulation, UnBeatables_Treinamento, catkin_ur3_ws, cooperative, ema_motion_analysis, VR_velocity, Fundamentos_Robotica_Grupo_EDRA, Fundamentos_Robotica_Grupo_Sparki, Fundamentos_Robotica_NAO_Coreograph, Fundamentos_Robotica_Grupo2_NAO_Coreograph, Fundamentos_Robotica_Grupo_2_Sparki, multi-camera-ros, Edubot, UnBeatables-Template-CPP, UnBeatables, ros-hpe-onnx, OpenSense, Tutorial-OpenSim-MOCO, imu_yostlab_basics, Hasomed-training, ros-mcp-UR3-antigravity, bayesianfiltering-cpp, ur3-mujoco-warp-drl-pushing, Edubot_2026, tutorial_documentacao_imu, imu-clinical-bottlenecks. Um administrador roda: python ferramentas/protecao.py lara-unb --simular e depois sem --simular.

## Todos os itens

| Item | Tipo | Vence | Revisar | Situação |
|---|---|---|---|---|
| Python 3.12 | sistema | 31/10/2028 | — | em dia |
| Máquina do GitHub Actions (ubuntu-latest) | sistema | — | 01/04/2027 | em dia |
| Ações do GitHub (checkout, setup-python, upload-artifact, codeql, scorecard) | sistema | — | 01/06/2027 | em dia |
| pylint, flake8 e cppcheck | sistema | — | 01/06/2027 | em dia |
| Qlty (manutenibilidade) | sistema | — | 01/06/2027 | em dia |
| OpenSSF Scorecard | sistema | — | 01/06/2027 | em dia |
| endoflife.date (fonte das datas deste arquivo) | sistema | — | 01/06/2027 | em dia |
| Material for MkDocs (site de documentação) | sistema | 05/05/2027 | — | em dia |
| Plano gratuito do GitHub para organizações | sistema | — | 01/06/2027 | em dia |
| Donos da organização | sistema | — | 01/03/2027 | em dia |
| Senhas e tokens da automação | sistema | — | 01/03/2027 | em dia |
| Token do robô de proteção (LARA_PROTECAO_TOKEN) | sistema | — | 01/03/2027 | em dia |
| Instruções de documentação testadas | sistema | — | 03/06/2027 | em dia |
| ROS 1 Noetic (última versão do ROS 1) | laboratório | 31/05/2025 | — | vencido, laboratório ciente até 01/06/2027 |
| ROS 2 Humble | laboratório | 31/05/2027 | — | em dia |
| Python 2 | laboratório | 01/01/2020 | — | vencido, laboratório ciente até 01/06/2027 |
| Imagem Docker python:2.7-slim (conferência dos arquivos em Python 2) | sistema | — | 01/06/2027 | em dia |
| industrial_ci (compilação e testes de pacotes ROS) | sistema | — | 01/06/2027 | em dia |
| Python 3.10 (padrão do Ubuntu 22.04 e do ROS 2 Humble) | laboratório | 01/10/2026 | — | vencido há 72 dias |
| Repositório sentinela (lara-unb/modelo-repositorio) | sistema | — | — | em dia |
| Proteção da branch principal | sistema | — | — | 4 repositório(s) sem proteção: teste-tutorial, projeto-teste, projeto-array, projeto-leitor-imu; 70 repositório(s) em que o código entra na main sem passar pela verificação (falta ligar a Qualidade LARA): sensors, rleg-overo, amora, utils, guide_robot, ema_common_msgs, Cyton-LARA, NeedleSteering, APIs-NDI-Digital, porthos, aramis, Publications, DOCUMENTS, ema_fes_rowing, dicas-programacao, gdatalogger, ema_fes_walking, LibCyton, Kyle_XY_Jesse_XX, gMatrix, lara-unb.github.io, openpose, ema_fes_cycling, yostlabs_3space_imu, hasomed_rehastim_stimulator, ema_ui, ema_supervisor, ema_vr_rehab, Estimulema, Modelo-tese-dissertacao-Ene-UnB-sharelatex, bluepill-STM32F103, gnss-iot-server, ema_stim_matrix, miguelabs_forcesensor, ema_controllers, ema_emg_simulink, athos, CoopRobo, ema_button, sram_powertap_pedals, ema_motion_analysis_imu, CoopRobo-pt, Jumpo_Draft, UnBeatables_Public, UnBeatables_Simulation, UnBeatables_Treinamento, catkin_ur3_ws, cooperative, ema_motion_analysis, VR_velocity, Fundamentos_Robotica_Grupo_EDRA, Fundamentos_Robotica_Grupo_Sparki, Fundamentos_Robotica_NAO_Coreograph, Fundamentos_Robotica_Grupo2_NAO_Coreograph, Fundamentos_Robotica_Grupo_2_Sparki, multi-camera-ros, Edubot, UnBeatables-Template-CPP, UnBeatables, ros-hpe-onnx, OpenSense, Tutorial-OpenSim-MOCO, imu_yostlab_basics, Hasomed-training, ros-mcp-UR3-antigravity, bayesianfiltering-cpp, ur3-mujoco-warp-drl-pushing, Edubot_2026, tutorial_documentacao_imu, imu-clinical-bottlenecks |
