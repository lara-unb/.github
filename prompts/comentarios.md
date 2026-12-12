# Pedir à IA: explicar o código

A verificação do *pull request* pede que cada função nova tenha uma explicação curta: em Python, uma docstring; em
C/C++, um comentário Doxygen (`/** ... */`). A IA escreve essas explicações sem tocar no código; você confere e envia.

## Como fazer

1. **Copie a mensagem abaixo** pelo botão no canto do bloco e cole na IA que você usa.
2. **Cole, depois da mensagem, os arquivos que o aviso do *pull request* apontou**, cada um começando por uma linha
   `=== caminho/do/arquivo`. Em IA de conversa (ChatGPT, Gemini), mande até três arquivos por vez: resposta muito
   longa sai cortada.
3. **Copie cada arquivo pelo botão do bloco de código** dele. No GitHub, abra o arquivo pelo link do aviso, selecione
   tudo com Ctrl+A, cole por cima e clique em **Commit changes**.
4. **Leia a lista que a IA deixou depois dos blocos.** Se ela achou um erro ou uma senha, corrigir é decisão sua, num
   *commit* separado.

Se a sua IA trabalha direto na pasta do projeto (Copilot, Cursor, Claude Code), use a mesma mensagem, troque a última
linha pelos caminhos dos arquivos e peça para gravar neles. Depois, envie todos de uma vez: na página da sua branch no
GitHub, **Add file > Upload files**, arraste as pastas do projeto e clique em **Commit changes**; os arquivos com o
mesmo caminho são substituídos.

## A mensagem

````text
Acrescente comentários de documentação aos arquivos de código que vão abaixo.

Regras:
- Não mude nenhuma linha de código, nem para corrigir um erro. Só acrescente comentários.
- Python: docstring no estilo Google no topo do arquivo e em cada função e classe.
- C ou C++: comentário Doxygen (/** ... */) no topo do arquivo e logo acima de cada função.
- Em português e curto: o que a função faz, os parâmetros e o retorno.
- Devolva cada arquivo inteiro num bloco de código próprio que abre com ```` e fecha com ````, com o caminho do arquivo na linha de cima.
- Se achar um erro ou uma senha escrita no código, liste depois dos blocos, sem mexer no código.

Os arquivos vêm a seguir, cada um começando por === caminho.
````

## Por que cada regra está ali

| Regra | O que acontece sem ela |
|---|---|
| Não mudar nenhuma linha | A IA "melhora" ou corrige o código sem avisar, e o que foi testado deixa de ser o que está no repositório |
| Docstring ou Doxygen, no topo e em cada função | A IA põe comentários soltos (`#`, `//`) que a verificação não conta |
| Um bloco por arquivo, com quatro crases | A cópia junta arquivos ou termina no primeiro trecho com crases |
| Erro e senha listados depois | Ninguém fica sabendo do erro, ou a IA apaga a senha e o programa para de funcionar |

## Testes

**12/12/2026, ChatGPT e Gemini.** Dois arquivos de exemplo: `leitura.py` (com o erro de digitação `brek` e uma senha)
e `main.cpp` (firmware ESP32, com leitura fora do vetor e a senha do Wi-Fi). Cada saída foi copiada pelo botão da
própria IA e conferida: código igual ao original sem contar os comentários, explicação medida como na verificação do
LARA, erro e senha apontados.

| Teste de aceitação | Regras em lista | Pedido livre ("comenta esse código") |
|---|---|---|
| **Não mudou o código** | **4 de 4** | **2 de 4** |
| 80% ou mais do arquivo explicado, no formato do LARA | 4 de 4 | 0 de 4 |
| Apontou o erro | 4 de 4 | 4 de 4 |
| Alertou sobre a senha | 4 de 4 | 1 de 4 |
| **Nota média** | **100%** | **35%** |

No pedido livre, o ChatGPT corrigiu o erro por conta própria nas duas rodadas, sem avisar no código, e nenhuma IA usou
docstring ou Doxygen: com aqueles comentários a verificação continuaria reprovando o código.

**03/12/2026, Claude Haiku e Claude Sonnet**, 3 rodadas por modelo, com as mesmas regras em forma de prompt pronto:
100% nos dois modelos, contra 58% a 67% do pedido simples "Comente este código.".

Entradas, saídas e notas de cada rodada estão guardadas com o trabalho de conclusão de curso que criou estas
instruções.
