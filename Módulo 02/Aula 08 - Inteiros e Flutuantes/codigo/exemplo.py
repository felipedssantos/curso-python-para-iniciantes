# Aula 08 — Números inteiros (int) e decimais (float)
# Leia os comentários durante a aula para explicar o que cada bloco faz.

# === 1. Números inteiros (int) e decimais (float) ===
# Números INTEIROS (int) não têm ponto decimal. Servem para contagens exatas,
# idades, anos, quantidades e também valores negativos ou zero.
quantidade = 3
temperatura = -4
print("Quantidade:", quantidade, "| Tipo:", type(quantidade))
print("Temperatura:", temperatura, "| Tipo:", type(temperatura))

# Números DECIMAIS (float) representam valores "quebrados", como dinheiro,
# alturas, notas e medidas.
# Regra de ouro: em Python usamos SEMPRE ponto (.), nunca vírgula (,).
preco_unitario = 49.90
altura = 1.75
print("Preço unitário:", preco_unitario, "| Tipo:", type(preco_unitario))
print("Altura:", altura, "| Tipo:", type(altura))


# === 2. Facilitando a leitura de números grandes com underline (_) ===
# Não podemos usar ponto para separar milhares (1.000.000), pois o ponto já
# indica casa decimal. Para facilitar a leitura humana, o Python aceita "_".
# Na hora de rodar, o Python ignora os underlines e guarda 212000000.
populacao_brasil = 212_000_000
print("População aproximada:", populacao_brasil)


# === 3. Cuidado: número entre aspas é TEXTO, não número! ===
# Quando colocamos aspas em "10", o Python trata como texto (str).
# O sinal "+" entre dois textos apenas gruda um texto no outro.
print("Texto '10' + '10' vira:", "10" + "10")

# Sem aspas, 10 é um número inteiro (int) de verdade, e "+" faz conta de soma.
print("Número 10 + 10 vira:", 10 + 10)


# === 4. Formatando casas decimais com :.2f ===
# Por padrão, se o float termina em zero (49.90), o Python esconde o zero final
# ao imprimir: mostra apenas 49.9.
print("Sem formatação, o zero final some:", preco_unitario)

# Dentro da f-string podemos controlar a exibição com ":.2f":
# - ":" inicia as opções de formatação
# - ".2" significa exatamente 2 casas após o ponto
# - "f" significa número decimal fixo (float)
print(f"Com formatação (:.2f): R$ {preco_unitario:.2f}")


# === 5. Curiosidade do float: por que 0.1 + 0.2 não dá 0.3 exato? ===
# Computadores armazenam números decimais em binário (zeros e uns), o que gera
# pequenas diferenças microscópicas em algumas frações.
soma_decimal = 0.1 + 0.2
print("0.1 + 0.2 puro no float:", soma_decimal)

# Para arredondar o valor matemático de fato, usamos round(valor, casas).
soma_arredondada = round(soma_decimal, 2)
print("Usando round(valor, 2):", soma_arredondada)

# E para exibir bonito com duas casas fixas na tela, usamos :.2f na f-string.
print(f"Usando f-string :.2f: {soma_decimal:.2f}")
