# Como pedir à IA

A IA pode preencher o README e explicar o código. Cada página abaixo tem uma **mensagem pronta**, curta, para copiar
pelo botão do bloco e colar na IA que você usa, e diz o que colar junto.

| O que fazer | Mensagem pronta |
|---|---|
| Preencher o README do modelo | [README](readme.md) |
| Explicar o código (docstring ou Doxygen) | [Explicar o código](comentarios.md) |

Nos testes do LARA, com ChatGPT, Gemini e Claude, as regras dessas mensagens deram 100% em todas as rodadas; o pedido
livre ("faz um readme pra esse projeto", "comenta esse código") ficou entre 35% e 76%.

## O que vale para qualquer pedido

1. **Diga o formato exato**: as seções, a ordem e o estilo, em vez de "faça um README bom".
2. **Proíba inventar e mexer**: só o que está no código; o que faltar fica `[PREENCHER]`; nenhuma linha mudada.
3. **Proteja os segredos**: se houver senha ou token, a IA não copia o valor.
4. **Peça um bloco de código com quatro crases** e copie pelo botão do bloco. O botão da resposta inteira tira a
   formatação.
5. **Confira**: o que vai para o repositório é responsabilidade de quem faz o *commit*.

!!! warning "Nunca cole na IA"
    Senhas, tokens, chaves, dados de pacientes ou qualquer dado pessoal de participantes de pesquisa.
