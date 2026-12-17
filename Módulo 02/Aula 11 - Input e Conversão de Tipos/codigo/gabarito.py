# Gabarito — Aula 11: Entrada com input() e conversão de tipos

# Exercício 1 — Calculando a idade em 2026:
# O nome já permanece como texto (str), então não precisa converter.
nome = input("Qual é o seu nome? ")
# O ano precisa virar inteiro (int) para podermos subtrair de 2026.
ano_nascimento = int(input("Em que ano você nasceu? "))
idade_aproximada = 2026 - ano_nascimento
print(f"Olá, {nome}! Em 2026 você faz aproximadamente {idade_aproximada} anos.")


# Exercício 2 — Total de uma compra:
# Preço pode ter centavos -> float(). Quantidade é contagem exata -> int().
preco_unitario = float(input("Preço unitário (R$): "))
quantidade = int(input("Quantidade: "))
total_compra = preco_unitario * quantidade
print(f"Total da compra: R$ {total_compra:.2f}")


# Exercício 3 — Soma e média de duas notas:
nota_1 = float(input("Digite a nota 1: "))
nota_2 = float(input("Digite a nota 2: "))

soma_notas = nota_1 + nota_2
# Parênteses garantem que a soma aconteça antes da divisão por 2.
media_notas = (nota_1 + nota_2) / 2
print(f"Soma: {soma_notas:.1f} | Média: {media_notas:.1f}")
