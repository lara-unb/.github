# 0013 — README de tópicos e mensagem pronta curta para a IA

- **Data:** 2026-12-12
- **Situação:** aceita; substitui a 0011

## Contexto

No teste de tarefa da manhã de 12/12, uma pessoa do laboratório publicou um firmware em C sem ajuda. A verificação
funcionou, mas o README final descrevia o código de exemplo do modelo, não o projeto dela, e os arquivos de exemplo
continuaram no repositório. Para pedir à IA, ela selecionou os itens da lista do site e copiou para a IA, um por um:
a lista da 0011 acabou sendo usada como mensagem pronta, só que com mais trabalho. O comentário dela foi que o teste
pedia muita coisa e repetida.

## Alternativas

1. Manter a lista da 0011 e só melhorar o texto.
2. Voltar ao prompt pronto longo de 03/12, que perdia a formatação na cópia.
3. README do modelo só com os títulos e, embaixo de cada um, um `[PREENCHER: ...]` dizendo o que vai ali; no site,
   como fazer e uma mensagem curta, num bloco com botão de copiar, que pede à IA para preencher esse modelo com as
   regras que deram 100% na 0011.

## Decisão

A alternativa 3. A verificação passa a barrar o *pull request* enquanto houver `[PREENCHER]` no topo do README, em
*Como instalar* ou em *Como rodar*; nas outras seções, a lacuna aparece no aviso como recomendação, com o link da
linha, para completar ou apagar a seção. O aviso também recomenda apagar os arquivos de exemplo do modelo quando o
`src/principal.py` de exemplo continua lá.

## Evidência

Teste de 12/12 (tarde) com ChatGPT e Gemini, copiando pelo botão do bloco: 4 READMEs e 4 arquivos de código (dois por
mensagem), todos com 100% nos critérios da 0011 (formato preservado, nada inventado, senha fora, código intacto, erro
e senha apontados). As duas IAs mantiveram os títulos e as seções fixas do modelo e devolveram um bloco por arquivo.

## Consequências

O aluno copia uma mensagem só e cola o README e o código. Sobram de 13 a 18 lacunas que a IA não tem como saber
(responsável, equipe, versões, demonstração); as do topo e de instalar e rodar precisam ser completadas antes de
juntar. Quem mudar o modelo do README precisa conferir a mensagem e o teste.
