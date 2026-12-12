# Pedir à IA: README

O README do modelo já vem com todos os títulos e, abaixo de cada um, um `[PREENCHER: ...]` dizendo o que vai ali. A
IA troca esses marcadores pelo que está no seu código; você confere e completa o que ela não tinha como saber.

## Como fazer

1. **Copie a mensagem abaixo** pelo botão no canto do bloco e cole na IA que você usa.
2. **Troque o parágrafo "O projeto"** por 2 a 5 frases suas: o que faz, para quê e com qual equipamento. É o que a IA
   não consegue tirar do código.
3. **Cole, depois da mensagem, o README do seu repositório** (no GitHub, abra o `README.md` e use o botão
   *Copy raw file*) **e os arquivos principais do projeto**, cada um começando por uma linha `=== caminho/do/arquivo`.
4. **Copie a resposta pelo botão do bloco de código**, não pelo botão da resposta inteira: o da resposta entrega texto
   sem formatação, e o README perde os títulos.
5. **Procure `[PREENCHER` no resultado** e complete o que sobrou (o responsável, a equipe, a data do teste). A
   verificação do *pull request* não deixa juntar enquanto houver um.

Se a sua IA trabalha direto na pasta do projeto (Copilot, Cursor, Claude Code), use a mesma mensagem e troque a última
linha por "O README.md e o código estão nesta pasta: grave o resultado no README.md".

## A mensagem

````text
Preencha o modelo de README do LARA que vai abaixo, para o meu projeto.

O projeto: (troque este parágrafo por 2 a 5 frases suas: o que faz, para quê e com qual equipamento)

Regras:
- Troque cada [PREENCHER: ...] pelo que ele pede, usando só o que está no código e nesta mensagem.
- O que não der para saber, deixe como [PREENCHER: ...] para eu completar. Não invente placa, pino, versão nem link.
- Não mude os títulos nem as seções Como contribuir, Como citar e Licença.
- Se o código tiver senha, token ou chave, não copie o valor.
- Responda só com o README inteiro, num único bloco de código que abre com ````markdown e fecha com ````.

Depois desta mensagem vêm o README do meu repositório e os arquivos do projeto, cada um começando por === caminho.
````

## Por que cada regra está ali

| Regra | O que acontece sem ela |
|---|---|
| Parágrafo "O projeto" escrito por você | A IA descreve o código, não o objetivo, e erra o equipamento |
| Só o que está no código; o resto fica `[PREENCHER]` | A IA inventa placa, pinos e links que parecem certos |
| Não mudar títulos | A verificação procura as seções pelo nome e reprova |
| Senha não entra | O README é público e fica no histórico mesmo depois de apagado |
| Bloco com quatro crases | Com três, a cópia termina no primeiro comando de instalação |

## Testes

**12/12/2026, ChatGPT e Gemini.** Dois projetos de exemplo fora do padrão (leitura serial em Python e firmware ESP32
em C++, os dois com uma senha no código), copiados pelo botão da própria IA, como um aluno faria, e conferidos pelo
checklist do LARA. Três jeitos de pedir: uma lista de regras escrita com palavras diferentes em cada caso, o prompt
pronto da versão anterior e um pedido livre ("faz um readme pra esse projeto").

| Jeito de pedir | Nota média | Como instalar e como rodar | O que deu errado |
|---|---|---|---|
| **Regras em lista, nas palavras do aluno** | **100%** | **4 de 4** | nada |
| Prompt pronto da versão anterior | 75% | 2 de 4 | a cópia saiu sem formatação; o marcador de lacuna sumiu |
| Pedido livre | 52% | 0 de 4 | README cortado no primeiro comando; placa, pinos e links inventados |

A mensagem acima junta as duas coisas: as regras que deram 100% e um texto pronto para copiar, porque no teste com
pessoas do laboratório quem pediu acabou copiando os itens da lista para a IA do mesmo jeito.

**03/12/2026, Claude Haiku e Claude Sonnet**, 3 rodadas por modelo nos mesmos projetos, com as mesmas regras em forma
de prompt pronto: 100% nos dois modelos, contra 71% a 76% do pedido simples "Escreva um README para este projeto",
que copiou a senha do código para o README em 8 de 12 rodadas.

Entradas, saídas e notas de cada rodada estão guardadas com o trabalho de conclusão de curso que criou estas
instruções.
