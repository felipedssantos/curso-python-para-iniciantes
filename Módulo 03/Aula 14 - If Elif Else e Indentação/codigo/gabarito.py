# Gabarito — Aula 14: Condicionais if, elif, else e indentação

# Exercício 1 — Par ou ímpar:
# input() lê texto (str); int() é a classe do tipo inteiro usada para conversão.
numero = int(input("Digite um número inteiro: "))

# "%" devolve o resto da divisão por 2: se for 0, o número é par.
if numero % 2 == 0:
    print(f"O número {numero} é PAR.")
else:
    print(f"O número {numero} é ÍMPAR.")


# Exercício 2 — Classificando a temperatura:
# float() é a classe do tipo decimal usada para converter a entrada.
temperatura = float(input("\nTemperatura atual (°C): "))

# Testamos do maior limite (>= 30) para o menor (>= 18), respeitando a ordem.
if temperatura >= 30:
    print("Dia quente!")
elif temperatura >= 18:
    print("Clima agradável.")
else:
    print("Dia frio!")


# Exercício 3 — Semáforo do orçamento:
renda = float(input("\nRenda mensal (R$): "))
despesas = float(input("Total de despesas (R$): "))
saldo = renda - despesas

if saldo > 0:
    print(f"Ótimo! Sobraram R$ {saldo:.2f} neste mês.")
elif saldo == 0:
    print("Atenção: o orçamento fechou exatamente no zero (R$ 0.00).")
else:
    # Multiplicar por -1 (ou usar -saldo) mostra o valor que faltou sem sinal negativo.
    print(f"Cuidado! Faltaram R$ {-saldo:.2f} neste mês.")
