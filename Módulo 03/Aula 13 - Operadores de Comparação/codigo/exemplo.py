# Aula 13 — Operadores de comparação (==, !=, >, <, >=, <=)
# Leia os comentários durante a aula para explicar o que cada peça é e faz.

# === 1. Os 6 operadores de comparação com números ===
# "=" é o operador de atribuição: guarda valores dentro de variáveis.
idade = 20
idade_minima = 18
preco_produto = 150.0
orcamento = 150.0

# "==", "!=", ">", "<", ">=" e "<=" são operadores de comparação.
# Eles fazem uma pergunta ao Python e SEMPRE devolvem um bool (True ou False).
# print() é uma função embutida que exibe o resultado na tela.
print("idade == 20:", idade == 20)                # Igual a? -> True
print("idade != 18:", idade != 18)                # Diferente de? -> True
print("idade > idade_minima:", idade > idade_minima)    # Maior que? -> True
print("idade < idade_minima:", idade < idade_minima)    # Menor que? -> False
print("preco >= orcamento:", preco_produto >= orcamento) # Maior ou igual? -> True
print("preco <= orcamento:", preco_produto <= orcamento) # Menor ou igual? -> True

# Também podemos guardar o resultado de uma comparação em uma variável.
# type() é uma função embutida que revela a classe/tipo do valor.
eh_maior_de_idade = idade >= idade_minima
print("Resultado guardado:", eh_maior_de_idade, "| Tipo:", type(eh_maior_de_idade))


# === 2. Diferença entre "=" (atribuir) e "==" (comparar) ===
# Um único "=" GUARDA o valor 10 na variável numero.
numero = 10
# Dois sinais "==" PERGUNTAM se numero é igual a 10 (não mudam o valor).
print("O número é igual a 10?", numero == 10)
print("O número é igual a 5?", numero == 5)
# Prova de que "==" não alterou a variável:
print("Valor atual da variável numero:", numero)


# === 3. Comparando textos (str) ===
# str é a classe/tipo de texto do Python.
# Comparações de texto também diferenciam maiúsculas de minúsculas (case-sensitive).
linguagem_cadastrada = "Python"
linguagem_digitada_certa = "Python"
linguagem_minuscula = "python"

print("Textos idênticos ('Python' == 'Python'):", linguagem_cadastrada == linguagem_digitada_certa)
print("Maiúscula vs minúscula ('Python' == 'python'):", linguagem_cadastrada == linguagem_minuscula)
print("São diferentes ('Python' != 'python')?:", linguagem_cadastrada != linguagem_minuscula)


# === 4. Comparação encadeada (atalho elegante do Python) ===
# Em Python podemos escrever intervalos parecidos com a matemática.
# "18 <= idade <= 65" pergunta se idade é >= 18 E <= 65 ao mesmo tempo.
dentro_da_faixa = 18 <= idade <= 65
print(f"A idade {idade} está entre 18 e 65 anos?", dentro_da_faixa)

idade_crianca = 10
print(f"A idade {idade_crianca} está entre 18 e 65 anos?", 18 <= idade_crianca <= 65)
