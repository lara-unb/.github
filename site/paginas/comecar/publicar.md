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

1. No repositório novo, clique em **Add file** → **Upload files** e arraste os arquivos do projeto. **Não envie**
   senhas, `.env` com valores reais, dados de pacientes nem arquivos gerados (`build/`, `__pycache__/`).
2. Em *Commit changes*, marque **Create a new branch for this commit and start a pull request** e clique em
   **Propose changes**.
3. Na tela seguinte, clique em **Create pull request**.

## Passo 3 — Ler o aviso da verificação

Em um ou dois minutos aparece no *pull request* um comentário **Verificação do LARA** com a lista do que falta. Cada
item tem um link que já abre o arquivo certo, na sua *branch*, para editar.

![Aviso da verificação no pull request, com o que falta e os links](../imagens/pr-barrado.png){ .print }

## Passo 4 — Documentar com a IA

Escreva o pedido do seu jeito, na IA que você usa, dizendo o que está nas listas:
[o que pedir para o README](../prompts/readme.md) e [o que pedir para explicar o código](../prompts/comentarios.md).

1. Peça a resposta **num bloco de código com quatro crases** e copie pelo **botão de copiar do bloco**.
2. No aviso, clique no link do arquivo (README ou código). Selecione tudo com **Ctrl+A** e cole por cima.
3. Complete o que a IA marcou com `[PREENCHER]`, por exemplo o seu nome como responsável.
4. Clique em **Commit changes** e deixe marcado *Commit directly to the …* com o nome da sua *branch*.

A verificação roda de novo sozinha e o aviso se atualiza.

## Passo 5 — Juntar

Quando o aviso disser **tudo certo**, clique em **Merge pull request** → **Confirm merge**. O projeto está na `main`.

![Verificação verde, pronta para juntar](../imagens/pr-verde.png){ .print }

## Passo 6 — Acabamentos (recomendados)

- **Topics**: na engrenagem ao lado de *About*, acrescente palavras como `python`, `ros2`, `imu` e o topic da área
  (`area-reabilitacao`, `area-movimento`, `area-movel`, `area-manipuladores`, `area-humanoides`, `area-ensino`,
  `area-ferramentas`, `area-medica` ou `area-laboratorio`).
- **Demonstração**: uma foto, GIF ou saída real do projeto na seção *Demonstração* do README.
- **Como citar**: ajuste o `CITATION.cff` com o seu nome.

!!! question "Travou em algum passo?"
    Abra uma *issue* em [lara-unb/.github](https://github.com/lara-unb/.github/issues) contando onde parou.
