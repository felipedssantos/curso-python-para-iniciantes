# Aula 12 — Mini-projeto 1: Calculadora de orçamento mensal no terminal
# Este projeto junta tudo o que aprendemos no Módulo 02:
# variáveis, tipos numéricos (float), operadores aritméticos, input() e f-strings.

# === 1. Cabeçalho visual no terminal ===
# Multiplicar um texto por um número inteiro repete o texto aquela quantidade de vezes.
# Aqui repetimos "=" 48 vezes para desenhar uma linha divisória limpa.
print("=" * 48)
print("  CALCULADORA DE ORÇAMENTO MENSAL")
print("=" * 48)
print("Informe os valores usando ponto nos centavos (ex: 1500.50).\n")


# === 2. Entrada de dados (coletando informações pelo teclado) ===
# O nome fica como texto (str), por isso usamos input() diretamente.
nome_usuario = input("Seu nome: ")

# Todos os valores em dinheiro podem ter centavos, então convertemos
# imediatamente o retorno do input() para decimal usando float().
renda_mensal = float(input("Renda mensal líquida (R$): "))
gasto_moradia = float(input("Gasto com moradia (R$): "))
gasto_alimentacao = float(input("Gasto com alimentação (R$): "))
gasto_transporte = float(input("Gasto com transporte (R$): "))
gasto_lazer = float(input("Gasto com lazer (R$): "))


# === 3. Processamento (cálculos do orçamento) ===
# Somamos todas as categorias para descobrir quanto sai por mês.
total_despesas = gasto_moradia + gasto_alimentacao + gasto_transporte + gasto_lazer

# O saldo restante é a renda menos tudo o que foi gasto no mês.
saldo_mensal = renda_mensal - total_despesas

# Para achar o percentual gasto: dividimos a despesa pela renda e multiplicamos por 100.
# Exemplo: 3400 / 5000 = 0.68 -> 0.68 * 100 = 68.0%.
percentual_gasto = (total_despesas / renda_mensal) * 100

# O restante até completar 100% é a fatia da renda que sobrou livre.
percentual_livre = 100 - percentual_gasto

# Se a pessoa mantiver esse mesmo saldo todos os meses, quanto junta em 12 meses?
economia_anual = saldo_mensal * 12


# === 4. Saída (exibindo o relatório formatado) ===
# Usamos ":.2f" para dinheiro (2 casas decimais) e ":.1f" para percentuais (1 casa decimal).
print("\n" + "=" * 48)
print(f"  RESUMO DO ORÇAMENTO DE {nome_usuario}")
print("=" * 48)
print(f"Renda mensal:       R$ {renda_mensal:.2f}")
print(f"Total de despesas:  R$ {total_despesas:.2f} ({percentual_gasto:.1f}% da renda)")
print(f"Saldo restante:     R$ {saldo_mensal:.2f} ({percentual_livre:.1f}% livre)")
print(f"Projeção em 1 ano:  R$ {economia_anual:.2f}")
print("=" * 48)
