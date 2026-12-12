# Publicar o meu projeto

Em uns 20 minutos o seu projeto fica num repositório do LARA, documentado e conferido pela verificação automática.
Serve um projeto em que você está trabalhando ou qualquer código que tenha.

!!! tip "O que é exigido"
    **README** dizendo o que é, como instalar e como rodar; **licença**; **descrição**; **`.gitignore`**; **nenhuma
    senha** no código; e **cada função nova explicada** (docstring em Python, Doxygen em C/C++). O modelo já traz
    quase tudo. Lista completa no [checklist](../regras/checklist.md).

## Passo 1 — Criar o repositório a partir do modelo

1. Abra o [repositório modelo](https://github.com/lara-unb/modelo-repositorio) e clique em **Use this template** →
   **Create a new repository**.
2. Preencha:
    - **Owner**: `lara-unb`. O GitHub sugere a sua conta: troque.
    - **Repository name**: minúsculas, com hífen, começando pelo tipo (`projeto-`, `pacote-`, `tutorial-`,
      `trabalho-` ou `artigo-`). Exemplo: `projeto-leitor-imu`.
    - **Description**: uma frase do que o projeto faz.
    - **Public**. Ao trocar o *Owner*, o GitHub muda para *Private* sozinho: volte para *Public*.
3. Clique em **Create repository**.

![Página do repositório modelo, com o botão Use this template](../imagens/modelo.png){ .print }

## Passo 2 — Enviar o código numa *branch*

A `main` só recebe mudanças por *pull request*. Por isso o código entra numa *branch*:

1. No repositório novo, clique em **Add file** → **Upload files**.
2. Abra a pasta do seu projeto no computador, selecione **tudo o que está dentro dela** (arquivos e subpastas) e
   arraste para a página. Não arraste a pasta de fora: se arrastar, tudo fica dentro de uma pasta a mais, longe do
   README. **Não envie** senhas, `.env` com valores reais, dados de pacientes nem arquivos gerados (`build/`,
   `__pycache__/`).
3. Se o seu projeto já tem um `README.md`, pode enviar junto: ele substitui o do modelo, e o aviso do passo 3 diz se
   falta alguma seção.
4. Embaixo, em *Commit changes*, há duas opções. Escolha a **segunda**, **Create a new branch for this commit and start
   a pull request**, e clique em **Propose changes**. A primeira, *Commit directly to the main branch*, não funciona,
   porque a `main` é protegida.
5. Na tela seguinte, o GitHub abre um texto com perguntas (*O que muda*, *Como testei*). Responda em uma linha cada,
   se souber; pode deixar em branco. Depois clique em **Create pull request**.

## Passo 3 — Ler o aviso da verificação

Em um ou dois minutos aparece no *pull request* um comentário **Verificação do LARA** com a lista do que falta. Cada
item tem um link que já abre o arquivo certo, na sua *branch*, para editar.

![Aviso da verificação no pull request, com o que falta e os links](../imagens/pr-barrado.png){ .print }

## Passo 4 — Documentar com a IA

O site tem uma mensagem pronta para cada tarefa. Abra a página, clique no botão de copiar do bloco e cole na IA que
você usa.

**README** — [mensagem pronta](../prompts/readme.md)

1. Na mensagem, troque o parágrafo **O projeto** por 2 a 5 frases suas: o que faz, para quê e com qual equipamento.
2. Depois da mensagem, cole o `README.md` do seu repositório (ele já vem do modelo, com um `[PREENCHER: ...]` embaixo
   de cada título) e os arquivos principais do projeto.
3. Copie a resposta pelo **botão do bloco de código**. No aviso, clique no link do README, selecione tudo com
   **Ctrl+A** e cole por cima.
4. Procure `[PREENCHER` e complete o que a IA não tinha como saber. Os do topo, de *Como instalar* e de *Como rodar*
   impedem juntar; nas outras seções, complete o que souber ou apague a seção que não se aplica.

**Código** — [mensagem pronta](../prompts/comentarios.md)

1. Cole a mensagem e, depois dela, os arquivos que o aviso apontou, até três por vez.
2. Copie cada arquivo pelo botão do bloco dele e cole por cima, pelo link de cada arquivo no aviso.

!!! tip "Muitos arquivos de uma vez"
    Se a sua IA trabalha direto na pasta do projeto (Copilot, Cursor, Claude Code), peça a explicação de todos os
    arquivos de uma vez. Depois, no GitHub, abra a sua *branch*, clique em **Add file** → **Upload files**, arraste
    as pastas do projeto e clique em **Commit changes**: os arquivos com o mesmo caminho são substituídos.

**Exemplos do modelo** — o modelo traz `src/principal.py`, `tests/test_principal.py`, `config/config.example.yaml` e
`requirements.txt` só como exemplo. Se o seu projeto não usa, apague-os pelos links da parte **Recomendado** do aviso,
para que a IA e quem chegar depois não confundam com o seu código.

Em cada arquivo, clique em **Commit changes** e deixe marcado *Commit directly to the …* com o nome da sua *branch*. A
verificação roda de novo sozinha e o aviso se atualiza.

## Passo 5 — Juntar

Quando o aviso disser **tudo certo**, clique em **Merge pull request** → **Confirm merge**. O projeto está na `main`.

![Verificação aprovada, pronta para juntar](../imagens/pr-verde.png){ .print }

## Passo 6 — Acabamentos (recomendados)

- **Topics**: na engrenagem ao lado de *About*, acrescente palavras como `python`, `ros2`, `imu` e o topic da área
  (`area-reabilitacao`, `area-movimento`, `area-movel`, `area-manipuladores`, `area-humanoides`, `area-ensino`,
  `area-ferramentas`, `area-medica` ou `area-laboratorio`).
- **Demonstração**: uma foto, GIF ou saída real do projeto na seção *Demonstração* do README.
- **Como citar**: ajuste o `CITATION.cff` com o seu nome.

!!! question "Travou em algum passo?"
    Abra uma *issue* em [lara-unb/.github](https://github.com/lara-unb/.github/issues) contando onde parou.
