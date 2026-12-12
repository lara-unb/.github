# Como pedir à IA

A IA pode escrever o README e explicar o código. Não há texto pronto para copiar: cada pessoa fala com a IA de um
jeito, e o que funciona é a mensagem dizer as coisas certas. Nos testes do LARA, com ChatGPT, Gemini e Claude, pedir
com as listas abaixo deu 100% em todas as rodadas; o pedido livre ficou entre 35% e 76%.

| O que fazer | O que pedir |
|---|---|
| Escrever o README | [lista do README](readme.md) |
| Explicar o código (docstring ou Doxygen) | [lista da explicação do código](comentarios.md) |

## O que vale para qualquer pedido

1. **Diga o formato exato**: as seções, a ordem e o estilo, em vez de "faça um README bom".
2. **Proíba inventar e mexer**: só o que está no código; o que faltar fica `[PREENCHER]`; nenhuma linha mudada.
3. **Proteja os segredos**: se houver senha ou token, a IA não copia o valor.
4. **Peça um bloco de código com quatro crases** e copie pelo botão do bloco. O botão da resposta inteira tira a
   formatação.
5. **Confira**: o que vai para o repositório é responsabilidade de quem faz o *commit*.

!!! warning "Nunca cole na IA"
    Senhas, tokens, chaves, dados de pacientes ou qualquer dado pessoal de participantes de pesquisa.
