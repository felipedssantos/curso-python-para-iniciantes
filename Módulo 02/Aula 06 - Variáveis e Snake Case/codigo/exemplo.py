# Aula 06 — Variáveis e padrão de nomes (snake_case)
# Leia os comentários durante a aula para explicar o que cada linha faz.

# === 1. Criando e exibindo variáveis ===
# Uma variável funciona como uma caixa com etiqueta na memória do computador.
# O sinal "=" não significa "igual" da matemática: ele manda o Python GUARDAR
# o valor da direita dentro da etiqueta (nome) da esquerda.
nome_aluno = "Lucas Pereira"
idade_aluno = 22

# Quando passamos a variável SEM aspas dentro do print(), o Python vai até
# a memória, pega o conteúdo guardado nela e mostra no terminal.
print("Nome guardado na variável:", nome_aluno)
print("Idade guardada na variável:", idade_aluno)

# Cuidado clássico de iniciante: se colocarmos aspas, vira texto comum
# e o Python imprime a palavra literal, em vez do valor guardado.
print("Atenção — com aspas imprime a palavra literal:", "nome_aluno")


# === 2. Atualizando (reatribuindo) o valor de uma variável ===
# O Python lê e executa o arquivo de cima para baixo, linha por linha.
# Aqui guardamos o número 1 dentro da variável "nivel_atual".
nivel_atual = 1
print("Nível inicial:", nivel_atual)

# Quando usamos "=" na mesma variável de novo, o valor antigo (1) é substituído
# pelo novo valor (2). A caixa agora guarda apenas o 2.
nivel_atual = 2
print("Nível atualizado:", nivel_atual)


# === 3. Copiando o valor de uma variável para outra ===
# Também podemos pegar o valor de uma variável existente e copiar para outra.
pontuacao_inicial = 10
pontuacao_final = pontuacao_inicial
print("Pontuação inicial:", pontuacao_inicial)
print("Pontuação final:", pontuacao_final)


# === 4. Regras de nomes, case-sensitive e padrão snake_case ===
# Regras obrigatórias do Python para nomes de variáveis:
# - Podem ter letras, números e underline (_)
# - NÃO podem começar com número (ex.: 1_lugar dá erro de sintaxe)
# - NÃO podem ter espaços (ex.: nome aluno dá erro de sintaxe)
# - NÃO podem usar palavras reservadas da linguagem (como print, if, for)
#
# Padrão recomendado em Python (snake_case):
# Tudo em minúsculas, sem acentos, separando palavras com underline (_).
# Exemplos bons: nome_completo, valor_da_compra, cidade_natal.

# Python diferencia letras maiúsculas de minúsculas (case-sensitive):
# "curso" e "Curso" são duas variáveis totalmente diferentes na memória!
curso = "Python para Iniciantes"
Curso = "Lógica de Programação"
print("Curso (minúsculo):", curso)
print("Curso (com C maiúsculo):", Curso)

# Convenção de constantes:
# Quando queremos sinalizar que um valor é fixo e não deveria ser alterado
# durante o programa, escrevemos o nome todo em MAIÚSCULAS com underline.
ANO_ATUAL = 2026
print("Ano atual (constante por convenção):", ANO_ATUAL)
