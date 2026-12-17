# Gabarito — Aula 09: Operadores aritméticos (+, -, *, /, //, %, **)

# Exercício 1 — Média escolar com parênteses:
nota_1 = 6.5
nota_2 = 8.0
nota_3 = 9.5

# Os parênteses garantem que as três notas sejam somadas antes da divisão por 3.
media_final = (nota_1 + nota_2 + nota_3) / 3
print(f"Média final: {media_final:.1f}")


# Exercício 2 — Convertendo minutos em horas e minutos:
total_minutos = 185
# 1 hora tem 60 minutos: "//" pega quantas horas completas cabem em 185.
horas = total_minutos // 60
# "%" devolve os minutos que sobraram além das horas completas.
minutos = total_minutos % 60
print(f"{total_minutos} minutos = {horas}h e {minutos}min")


# Exercício 3 — Movimentação bancária com += e -=:
saldo = 500.00
print(f"Saldo inicial: R$ {saldo:.2f}")

# Soma 320.00 ao saldo atual (equivale a saldo = saldo + 320.00)
saldo += 320.00
# Subtrai 145.50 do saldo atual (equivale a saldo = saldo - 145.50)
saldo -= 145.50
print(f"Saldo final: R$ {saldo:.2f}")
