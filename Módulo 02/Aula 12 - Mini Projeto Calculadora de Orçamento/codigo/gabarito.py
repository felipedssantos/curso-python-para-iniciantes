# Gabarito — Aula 12: Evoluindo a Calculadora de Orçamento Mensal

# === 1. Cabeçalho ===
print("=" * 48)
print("  CALCULADORA DE ORÇAMENTO MENSAL (V2)")
print("=" * 48)
print("Informe os valores usando ponto nos centavos (ex: 1500.50).\n")

# === 2. Entrada de dados (incluindo a nova categoria Educação) ===
nome_usuario = input("Seu nome: ")
renda_mensal = float(input("Renda mensal líquida (R$): "))
gasto_moradia = float(input("Gasto com moradia (R$): "))
gasto_alimentacao = float(input("Gasto com alimentação (R$): "))
gasto_transporte = float(input("Gasto com transporte (R$): "))
gasto_lazer = float(input("Gasto com lazer (R$): "))
gasto_educacao = float(input("Gasto com educação/cursos (R$): "))

# === 3. Processamento (incluindo gasto diário e reserva de 6 meses) ===
total_despesas = (
    gasto_moradia
    + gasto_alimentacao
    + gasto_transporte
    + gasto_lazer
    + gasto_educacao
)
saldo_mensal = renda_mensal - total_despesas
percentual_gasto = (total_despesas / renda_mensal) * 100
percentual_livre = 100 - percentual_gasto

# Melhoria 2: divide o saldo restante por um mês padrão de 30 dias.
disponivel_por_dia = saldo_mensal / 30

# Projeção anual mantendo o mesmo saldo mensal.
economia_anual = saldo_mensal * 12

# Melhoria 3: reserva de emergência recomendada de 6 meses de custo de vida.
reserva_emergencia = total_despesas * 6

# === 4. Saída formatada ===
print("\n" + "=" * 48)
print(f"  RESUMO COMPLETO DE {nome_usuario}")
print("=" * 48)
print(f"Renda mensal:          R$ {renda_mensal:.2f}")
print(f"Total de despesas:     R$ {total_despesas:.2f} ({percentual_gasto:.1f}% da renda)")
print(f"Saldo restante:        R$ {saldo_mensal:.2f} ({percentual_livre:.1f}% livre)")
print(f"Disponível por dia:    R$ {disponivel_por_dia:.2f}")
print(f"Projeção em 1 ano:     R$ {economia_anual:.2f}")
print(f"Reserva ideal (6 m.):  R$ {reserva_emergencia:.2f}")
print("=" * 48)
