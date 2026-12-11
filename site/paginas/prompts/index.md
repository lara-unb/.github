# Como pedir à IA

Pode usar IA para documentar: é o jeito mais rápido de deixar um projeto no padrão. Mas o pedido faz diferença. Nos
testes do LARA, o pedido simples "escreva um README para este projeto" copiou a senha que estava no código para o
README em até 5 de 6 tentativas. Os prompts prontos não fizeram isso nenhuma vez.

## Os prompts prontos

| Prompt | Para quê | Resultado nos testes |
|---|---|---|
| [README](readme.md) | escrever o README completo a partir do código e da sua ideia | 100% dos itens, contra 71% a 76% do pedido simples |
| [Comentários](comentarios.md) | explicar cada arquivo e função no padrão (docstring ou Doxygen) sem mudar o código | todas as funções explicadas, código intacto |

## Como escrever um bom pedido

Se precisar de um pedido que não está aqui, siga a mesma receita dos prompts prontos:

1. **Diga quem vai ler.** "Quem vai ler é outro aluno, que pode não ser da área de software."
2. **Dê o formato exato.** Liste as seções, a ordem e o estilo, em vez de "faça um README bom".
3. **Proíba inventar.** "Use só o que está no código. Se faltar algo, escreva `<<preencher>>`."
4. **Proteja os segredos.** "Se o código tiver senha ou token, não copie o valor."
5. **Peça só o resultado.** "Devolva só o conteúdo do arquivo, sem comentários antes ou depois."
6. **Confira.** O que vai para o repositório é responsabilidade de quem faz o *commit*.

!!! warning "Nunca cole na IA"
    Senhas, tokens, chaves, dados de pacientes ou qualquer dado pessoal de participantes de pesquisa.
