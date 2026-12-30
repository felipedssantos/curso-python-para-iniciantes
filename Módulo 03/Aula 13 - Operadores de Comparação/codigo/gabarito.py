# Gabarito — Aula 13: Operadores de comparação (==, !=, >, <, >=, <=)

# Exercício 1 — Maior de idade:
# input() é uma função embutida que lê do teclado e devolve texto (str).
# int() é a classe do tipo inteiro, usada aqui para converter o texto em número inteiro.
idade = int(input("Qual é a sua idade? "))

# O operador ">=" compara os dois números e devolve um bool (True ou False).
eh_maior_de_idade = idade >= 18
print(f"É maior de idade? {eh_maior_de_idade}")


# Exercício 2 — Conferindo duas senhas:
# Senhas permanecem como str (texto), pois podem conter letras e zeros à esquerda.
senha_1 = input("Digite a senha: ")
senha_2 = input("Confirme a senha: ")

# "==" verifica se os textos são exatamente iguais; "!=" verifica se são diferentes.
print(f"Senhas iguais? {senha_1 == senha_2}")
print(f"Senhas diferentes? {senha_1 != senha_2}")


# Exercício 3 — Nota na faixa de aprovação:
# float() é a classe do tipo decimal, usada aqui para converter o texto em float.
nota = float(input("Digite a nota (0 a 10): "))

# Comparação encadeada: pergunta se 7.0 <= nota E nota <= 10.0 ao mesmo tempo.
aprovado_na_faixa = 7.0 <= nota <= 10.0
print(f"Nota na faixa de aprovação (7.0 a 10.0)? {aprovado_na_faixa}")
