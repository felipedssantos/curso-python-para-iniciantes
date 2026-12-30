# Gabarito — Aula 15: Operadores lógicos (and, or, not)

# Exercício 1 — Login simples com "and":
# input() é uma função embutida que devolve texto (str).
usuario = input("Usuário: ")
senha = input("Senha: ")

# Com "and", os dois lados precisam ser True ao mesmo tempo.
if usuario == "admin" and senha == "1234":
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha inválidos.")


# Exercício 2 — Regra de desconto com "or":
# float() é a classe do tipo decimal usada para converter a entrada em número.
valor_compra = float(input("\nValor da compra (R$): "))
cupom = input("Cupom (deixe vazio se não tiver): ")

# Com "or", basta uma das duas condições ser True para ganhar o desconto.
if valor_compra >= 150.0 or cupom == "VIP":
    print("Desconto aplicado!")
else:
    print("Compra sem desconto.")


# Exercício 3 — Controle de bloqueio com "not":
conta_bloqueada = False

# "not" inverte False para True, entrando no bloco de acesso liberado.
if not conta_bloqueada:
    print("\nAcesso liberado! Bem-vindo de volta.")
else:
    print("\nAcesso negado: sua conta está bloqueada.")
