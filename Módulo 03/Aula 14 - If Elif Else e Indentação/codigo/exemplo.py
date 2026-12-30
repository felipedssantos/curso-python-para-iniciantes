# Aula 14 — Condicionais if, elif, else e indentação
# Leia os comentários durante a aula para explicar o que cada peça é e faz.

# === 1. if simples e como funciona a indentação ===
# "if" é uma palavra-chave reservada (keyword) da linguagem — não é função nem classe.
# Os dois-pontos ":" marcam o início de um bloco.
# O recuo de 4 espaços (indentação) diz quais linhas pertencem ao "if".
idade = 20

if idade >= 18:
    print("Você é maior de idade.")
    print("Entrada liberada no evento!")

# Esta linha voltou para a margem esquerda (sem indentação):
# ela NÃO faz parte do "if", então roda sempre.
print("Esta linha sempre é executada.\n")


# === 2. if + else (dois caminhos exatos) ===
# "else" é uma palavra-chave reservada que roda apenas quando o "if" for False.
# Nunca colocamos condição na frente do "else" — ele é o caminho padrão ("senão").
saldo = 120.00
valor_compra = 150.00

if saldo >= valor_compra:
    # print() é uma função embutida que exibe texto no terminal.
    print("Compra aprovada!")
    print(f"Novo saldo: R$ {saldo - valor_compra:.2f}")
else:
    falta = valor_compra - saldo
    print("Saldo insuficiente para concluir a compra.")
    print(f"Faltam R$ {falta:.2f}.")


# === 3. if + elif + else (vários caminhos) ===
# "elif" (abreviação de "else if") é uma palavra-chave reservada para testar
# outra condição somente se as condições acima tiverem sido False.
# input() é uma função embutida que lê texto (str) do teclado.
# float() é a classe do tipo decimal, usada aqui para converter o texto em float.
print("\n--- Classificação de Nota ---")
nota = float(input("Digite a nota do aluno (0 a 10): "))

# O Python testa de CIMA para BAIXO e para no PRIMEIRO bloco verdadeiro!
if nota >= 7.0:
    print("Situação: Aprovado! Parabéns!")
elif nota >= 5.0:
    print("Situação: Recuperação.")
else:
    print("Situação: Reprovado.")


# === 4. Por que a ORDEM das condições importa ===
# Imagine se tivéssemos testado "nota >= 5.0" ANTES de "nota >= 7.0":
# para uma nota 9.0, a primeira pergunta (9.0 >= 5.0) já daria True!
# O Python entraria no bloco de "Recuperação" e nem chegaria a testar ">= 7.0".
# Regra prática: em faixas numéricas com ">=", teste sempre do MAIOR para o MENOR.
print("Fim da verificação da nota.")
