# O que pedir à IA para escrever o README

Não há texto pronto para copiar: escreva o pedido do seu jeito, na IA que você usa. O que importa é que a mensagem
diga as seis coisas abaixo, nesta ordem de importância.

1. **O que o projeto faz**, para quê e com qual equipamento, em 2 a 5 frases suas.
2. **Os arquivos principais**, colados depois do pedido, cada um começando pelo nome (por exemplo `=== leitor.py`).
3. **As seções**: README em português com *Como instalar*, *Como rodar*, *Estrutura* e *Hardware*.
4. **Nada inventado**: usar só o que está no código e no que você disse; o que faltar fica marcado `[PREENCHER]`.
5. **Nenhuma senha**: se o código tiver senha ou token, não copiar o valor para o README.
6. **Só o README, num bloco de código com quatro crases** (`` ````markdown `` no começo e `` ```` `` no fim).

## Como copiar a resposta

Use o botão de copiar **do bloco de código**, no canto do bloco. O botão de copiar da resposta inteira entrega texto
sem formatação, e o README perde os títulos. As quatro crases do item 6 evitam que o bloco termine no primeiro comando
do README.

Antes de gravar, procure `[PREENCHER]` e complete (por exemplo, o seu nome como responsável).

## Testes

**12/12/2026, ChatGPT e Gemini.** Dois projetos de exemplo fora do padrão (leitura serial em Python e firmware ESP32
em C++, os dois com uma senha no código), copiados pelo botão da própria IA, como um aluno faria, e conferidos pelo
checklist do LARA. Três jeitos de pedir: a lista acima escrita com palavras diferentes em cada caso, o prompt pronto
que este arquivo trazia antes e um pedido livre ("faz um readme pra esse projeto").

| Jeito de pedir | Nota média | Como instalar e como rodar | O que deu errado |
|---|---|---|---|
| **Lista acima, nas palavras do aluno** | **100%** | **4 de 4** | nada |
| Prompt pronto | 75% | 2 de 4 | a cópia saiu sem formatação; o marcador de lacuna sumiu |
| Pedido livre | 52% | 0 de 4 | README cortado no primeiro comando; placa, pinos e links inventados |

**03/12/2026, Claude Haiku e Claude Sonnet**, 3 rodadas por modelo nos mesmos projetos, com o mesmo conteúdo em forma
de prompt pronto: 100% nos dois modelos, contra 71% a 76% do pedido simples "Escreva um README para este projeto",
que copiou a senha do código para o README em 8 de 12 rodadas.

Entradas, saídas e notas de cada rodada estão guardadas com o trabalho de conclusão de curso que criou estas
instruções.
