# Aula 15 — Operadores lógicos (and, or, not)
# Leia os comentários durante a aula para explicar o que cada peça é e faz.

# === 1. Operador "and" (E) — TODAS as condições precisam ser True ===
# "and" é uma palavra-chave reservada (keyword) que funciona como operador lógico.
# Exemplo: para entrar no show, a pessoa precisa ter 18+ anos E ter ingresso.
idade = 20
tem_ingresso = True  # bool (classe/tipo lógico): True significa "sim"

if idade >= 18 and tem_ingresso:
    # print() é uma função embutida que exibe mensagens no terminal.
    print("Entrada liberada! Bom show!")
else:
    print("Entrada negada: é preciso ter 18 anos ou mais E possuir ingresso.")


# === 2. Operador "or" (OU) — basta UMA condição ser True ===
# "or" é uma palavra-chave reservada que devolve True se qualquer lado for True.
# Exemplo: frete grátis se a compra for >= 200.00 OU se o cliente for VIP.
valor_compra = 120.00
eh_cliente_vip = True

if valor_compra >= 200.00 or eh_cliente_vip:
    print("Você ganhou frete grátis!")
else:
    print("Frete cobrado normalmente.")


# === 3. Operador "not" (NÃO) — inverte o booleano ===
# "not" é uma palavra-chave reservada que transforma False em True e vice-versa.
# É muito usado para deixar a leitura do "if" parecida com português natural.
esta_bloqueado = False

if not esta_bloqueado:
    print("Conta ativa: acesso ao sistema liberado.")
else:
    print("Conta bloqueada: entre em contato com o suporte.")


# === 4. Combinando and + or com parênteses (e pegadinha clássica do "or") ===
# Precedência natural do Python: primeiro "not", depois "and", por último "or".
# Mesmo assim, usar parênteses () deixa a regra muito mais clara de ler!
dia_da_semana = "domingo"
tem_feriado = False

# Atenção à pegadinha clássica:
# ERRADO: if dia_da_semana == "sabado" or "domingo":  ("domingo" sozinho é sempre True!)
# CERTO: repetir a comparação dos dois lados do "or":
eh_dia_de_descanso = (dia_da_semana == "sabado" or dia_da_semana == "domingo") or tem_feriado

if eh_dia_de_descanso:
    print(f"Hoje ({dia_da_semana}) é dia de descanso!")
else:
    print(f"Hoje ({dia_da_semana}) é dia útil.")

# Exemplo combinando parênteses, "or" e "and":
tem_autorizacao_pais = False
if (idade >= 18 or tem_autorizacao_pais) and tem_ingresso:
    print("Check-in confirmado (regra combinada).")
else:
    print("Check-in não permitido (regra combinada).")
