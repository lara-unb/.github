# Continuar um projeto

Pegar o trabalho de quem já saiu é a situação mais comum no laboratório, e a mais difícil. Siga esta ordem.

## 1. Ache o repositório

Na [página da organização](https://github.com/lara-unb), a tabela de repositórios mostra a descrição, a data da
última mudança e o selo da verificação. Use a busca da organização com palavras do projeto (`imu`, `fes`,
`exoesqueleto`). Se não achar, pergunte ao orientador: o código pode estar numa conta pessoal, e o primeiro passo é
trazê-lo para a organização.

## 2. Leia nesta ordem

1. **README**: o que é, como instalar, como rodar e quem era o responsável.
2. **Ambiente testado**: sistema, versão do ROS, do Python e a placa. Projeto antigo em ROS 1 ou Python 2 é
   permitido, e o README diz por quê.
3. **Issues** abertas e **pull requests** antigos: é ali que ficam as dúvidas e as decisões.
4. **CHANGELOG.md** e as *releases*: o que funcionava em cada momento, por exemplo na data de uma defesa.

## 3. Rode antes de mudar

Siga o README exatamente como está. Onde ele falhar, anote: **o primeiro *pull request* de quem continua um projeto
deve ser a correção do README**. É a contribuição mais útil para o próximo aluno.

## 4. Mude aos poucos

Cada mudança numa *branch*, com *pull request* aprovado pela verificação. Você não precisa documentar o projeto inteiro
de uma vez: a verificação só cobra a explicação das funções que você **criou ou mexeu** (a regra do escoteiro:
deixe o que você tocou melhor do que encontrou).

## 5. Se o repositório ainda não está no padrão

Ligue a verificação: aba **Actions** → **New workflow** → **Qualidade LARA** → **Configure** → **Commit**. Na
primeira execução ela mostra a nota do checklist e o que falta, sem bloquear o que já existia.
