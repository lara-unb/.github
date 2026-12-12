# O que pedir à IA para explicar o código

Mande um arquivo por vez e escreva o pedido do seu jeito. A mensagem precisa dizer estas cinco coisas, nesta ordem de
importância.

1. **Não mudar nenhuma linha do código**, nem para corrigir: só acrescentar as explicações.
2. **O formato**: em Python, docstring no estilo Google no topo do arquivo e em cada função; em C/C++, comentário
   Doxygen (`/** ... */`) no topo do arquivo e acima de cada função.
3. **Em português.**
4. **Erros e senhas depois do código**: se a IA achar um erro ou uma senha escrita, listar depois do bloco, sem mexer.
5. **O arquivo inteiro num bloco de código com quatro crases** (`` ````python `` ou `` ````cpp `` no começo).

## Como copiar a resposta

Use o botão de copiar **do bloco de código**. No GitHub, abra o arquivo pelo lápis (ou pelo link do aviso no *pull
request*), selecione tudo com Ctrl+A e cole por cima. Leia a lista de erros que a IA deixou depois do bloco: corrigir
é decisão sua, num *commit* separado.

## Testes

**12/12/2026, ChatGPT e Gemini.** Dois arquivos de exemplo: `leitura.py` (com o erro de digitação `brek` e uma senha)
e `main.cpp` (firmware ESP32, com leitura fora do vetor e a senha do Wi-Fi). Cada saída foi copiada pelo botão da
própria IA e conferida: código igual ao original sem contar os comentários, explicação medida como na verificação do
LARA, erro e senha apontados.

| Teste de aceitação | Lista acima | Pedido livre ("comenta esse código") |
|---|---|---|
| **Não mudou o código** | **4 de 4** | **2 de 4** |
| 80% ou mais do arquivo explicado, no formato do LARA | 4 de 4 | 0 de 4 |
| Apontou o erro | 4 de 4 | 4 de 4 |
| Alertou sobre a senha | 4 de 4 | 1 de 4 |
| **Nota média** | **100%** | **35%** |

No pedido livre, o ChatGPT corrigiu o erro por conta própria nas duas rodadas, sem avisar no código, e nenhuma IA usou
docstring ou Doxygen: com aqueles comentários a verificação continuaria vermelha.

**03/12/2026, Claude Haiku e Claude Sonnet**, 3 rodadas por modelo, com o mesmo conteúdo em forma de prompt pronto:
100% nos dois modelos, contra 58% a 67% do pedido simples "Comente este código.".

Entradas, saídas e notas de cada rodada estão guardadas com o trabalho de conclusão de curso que criou estas
instruções.
