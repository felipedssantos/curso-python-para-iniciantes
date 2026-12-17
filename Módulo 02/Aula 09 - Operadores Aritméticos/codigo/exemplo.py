# Aula 09 — Operadores aritméticos (+, -, *, /, //, %, **)
# Leia os comentários durante a aula para explicar o que cada operador faz.

# === 1. As 4 operações básicas (+, -, *, /) ===
a = 10
b = 3

print("10 + 3 =", a + b)  # Adição: soma os dois valores
print("10 - 3 =", a - b)  # Subtração: tira b de a
print("10 * 3 =", a * b)  # Multiplicação: usa asterisco (*), nunca "x"

# Atenção à divisão normal (/):
# Mesmo quando a conta é exata (10 dividido por 2), o operador "/" SEMPRE
# devolve um número decimal (float): 5.0 em vez de 5.
divisao_exata = 10 / 2
print("10 / 2 =", divisao_exata, "| Tipo:", type(divisao_exata))


# === 2. Divisão inteira (//), resto (%) e potência (**) ===
# Exemplo prático: quantas horas completas e quantos minutos sobram em 135 minutos?
total_minutos = 135

# "//" (divisão inteira) diz quantas vezes inteiras o 60 cabe dentro de 135 (2 horas).
# Ele descarta tudo o que vier depois da vírgula.
horas = total_minutos // 60

# "%" (módulo / resto) diz exatamente quanto SOBROU depois da divisão inteira (15 minutos).
minutos_restantes = total_minutos % 60
print(f"{total_minutos} minutos equivalem a {horas}h e {minutos_restantes}min")

# O operador "%" também é muito usado para descobrir se um número é par ou ímpar:
# se o resto da divisão por 2 for 0, é par; se for 1, é ímpar.
print("Resto de 10 dividido por 2:", 10 % 2)
print("Resto de 11 dividido por 2:", 11 % 2)

# "**" (potência) eleva um número ao outro.
# Cuidado: em Python não se usa "^" para potência, e sim dois asteriscos (**).
print("2 elevado a 3 (2 ** 3):", 2 ** 3)
lado_quadrado = 5
area_quadrado = lado_quadrado ** 2
print(f"Área de um quadrado de lado {lado_quadrado}m: {area_quadrado} m²")


# === 3. Ordem das contas (precedência) e parênteses ===
# O Python segue a mesma prioridade da matemática:
# 1º Parênteses ()
# 2º Potência **
# 3º Multiplicação e divisões (*, /, //, %) da esquerda para a direita
# 4º Adição e subtração (+, -) da esquerda para a direita
nota_1 = 7.0
nota_2 = 8.0
nota_3 = 9.0

# Sem parênteses, o Python divide apenas nota_3 por 3 primeiro (9 / 3 = 3)
# e depois soma 7 + 8 + 3 = 18.0. Resultado totalmente errado para uma média!
media_errada = nota_1 + nota_2 + nota_3 / 3

# Com parênteses, forçamos a soma acontecer antes da divisão: (24) / 3 = 8.0.
media_certa = (nota_1 + nota_2 + nota_3) / 3

print(f"Sem parênteses (ERRADO): {media_errada:.1f}")
print(f"Com parênteses (CERTO): {media_certa:.1f}")


# === 4. Operadores de atualização rápida (+= e -=) ===
# Muito comuns para somar ou descontar valores da mesma variável sem repetir o nome dela.
saldo = 1000.00
print(f"Saldo inicial: R$ {saldo:.2f}")

# "saldo += 250" é um atalho exato para "saldo = saldo + 250"
saldo += 250.00
print(f"Após depósito (+= 250): R$ {saldo:.2f}")

# "saldo -= 180" é um atalho exato para "saldo = saldo - 180"
saldo -= 180.00
print(f"Após pagar conta (-= 180): R$ {saldo:.2f}")
