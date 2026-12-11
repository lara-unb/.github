# Publicar o meu projeto

Em uns 20 a 30 minutos o seu projeto fica num repositório do LARA, documentado e conferido pela verificação
automática. Você pode usar um projeto em que está trabalhando ou qualquer código que tenha. A IA escreve a maior
parte da documentação com os prompts prontos: o seu trabalho é revisar.

!!! tip "O que é exigido"
    Para a verificação ficar verde, o repositório precisa de: **README** dizendo o que é, como instalar e como rodar;
    **licença**; **descrição**; **`.gitignore`**; **nenhuma senha** no código; e **cada função nova explicada**
    (docstring em Python, Doxygen em C/C++). O modelo já traz quase tudo. A lista completa está no
    [checklist](../regras/checklist.md).

## Passo 1 — Criar o repositório a partir do modelo

1. Abra o [repositório modelo](https://github.com/lara-unb/modelo-repositorio).
2. Clique no botão verde **Use this template** → **Create a new repository**.
3. Preencha:
    - **Owner**: `lara-unb`.
    - **Repository name**: em minúsculas, com hífen e começando pelo tipo: `projeto-`, `pacote-`, `tutorial-`,
      `trabalho-` ou `artigo-`. Exemplo: `projeto-leitor-imu`.
    - **Description**: uma frase dizendo o que o projeto faz. Exemplo: *Leitura e gravação de ângulos de uma IMU
      pela porta serial*.
    - **Public**.
4. Clique em **Create repository**.

![Página do repositório modelo, com o botão Use this template](../imagens/modelo.png){ .print }

## Passo 2 — Pôr o seu código numa *branch*

A versão principal (`main`) só recebe mudanças por *pull request*, depois da verificação. Por isso o código entra
numa *branch*:

1. No seu repositório novo, clique em **Add file** → **Upload files**.
2. Arraste os arquivos do projeto (código, `requirements.txt`, imagens). **Não envie** senhas, `.env` com valores
   reais, dados de pacientes nem arquivos gerados (`build/`, `__pycache__/`).
3. Embaixo, em *Commit changes*, escreva a mensagem `feat: código inicial do projeto`, marque
   **Create a new branch for this commit and start a pull request** e clique em **Propose changes**.
4. Na tela seguinte, clique em **Create pull request**.

## Passo 3 — Documentar com a IA

Abra a IA que você usa (ChatGPT, Claude, Gemini, Copilot) e use os dois prompts prontos. Eles foram testados
e evitam os erros mais comuns, como copiar uma senha do código para o README.

1. **README**: copie o [prompt do README](../prompts/readme.md), troque o trecho da ideia pelas suas palavras e
   cole os arquivos principais do código onde ele indica. A IA devolve o README inteiro.
2. **Comentários do código**: copie o [prompt dos comentários](../prompts/comentarios.md) e cole um arquivo por vez.
   A IA devolve o arquivo com a explicação de cada função, sem mudar o código.
3. Revise o que a IA escreveu. Onde ela deixou `<<preencher>>`, complete (por exemplo, o seu nome como
   responsável).

Para pôr o resultado no repositório, abra o *pull request* → aba **Files changed** → nos três pontos do arquivo,
**Edit file**. Também dá para ir na sua *branch* e editar o `README.md` pelo lápis. Cole o texto, escreva a mensagem
`docs: README e comentários do código` e grave **na mesma *branch***.

## Passo 4 — Esperar a verificação e juntar

No *pull request* aparece a verificação **Qualidade LARA**. Ela leva um ou dois minutos.

- **Verde**: clique em **Merge pull request** → **Confirm merge**. Pronto, o projeto está na `main`.
- **Vermelha**: clique em **Details**. O resumo em português diz o que falta e como resolver, e a aba
  **Files changed** marca a linha do problema. Corrija na mesma *branch*, e a verificação roda de novo.

![Verificação apontando uma função sem explicação, na própria linha](../imagens/pr-barrado.png){ .print }

![Verificação verde, pronta para juntar](../imagens/pr-verde.png){ .print }

## Passo 5 — Acabamentos (recomendados)

- **Topics**: na engrenagem ao lado de *About*, acrescente palavras como `python`, `ros2`, `imu` e o topic da área (`area-reabilitacao`, `area-movimento`, `area-movel`, `area-manipuladores`, `area-humanoides`, `area-ensino`, `area-ferramentas`, `area-medica` ou `area-laboratorio`), para o projeto aparecer no grupo certo da página da organização.
- **Demonstração**: uma foto, GIF ou saída real do projeto funcionando na seção *Demonstração* do README.
- **Como citar**: ajuste o `CITATION.cff` com o seu nome; o GitHub passa a mostrar *Cite this repository*.

!!! question "Travou em algum passo?"
    Abra uma *issue* em [lara-unb/.github](https://github.com/lara-unb/.github/issues) contando onde parou. É assim
    que este guia melhora.
