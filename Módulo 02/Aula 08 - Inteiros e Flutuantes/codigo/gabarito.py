# Gabarito — Aula 08: Números inteiros (int) e decimais (float)

# Exercício 1 — Identificando int e float:
# Sem ponto decimal -> int. Com ponto decimal -> float.
estoque = 40
preco = 89.5

print(f"Estoque: {estoque} | Tipo: {type(estoque)}")
print(f"Preço: {preco} | Tipo: {type(preco)}")


# Exercício 2 — Etiqueta de preço com duas casas decimais:
valor_cafe = 12.5
# O especificador :.2f garante que sempre apareçam duas casas decimais na tela.
print(f"Valor do café: R$ {valor_cafe:.2f}")


# Exercício 3 — Número grande com _ e arredondamento:
# Os underlines tornam o número grande mais fácil de ler no código, mas não mudam o valor.
faturamento_anual = 1_250_000
media_bruta = 8.66666

# round(numero, 2) arredonda o valor para 2 casas decimais.
media_arredondada = round(media_bruta, 2)

print(f"Faturamento anual: {faturamento_anual}")
print(f"Média arredondada: {media_arredondada}")
