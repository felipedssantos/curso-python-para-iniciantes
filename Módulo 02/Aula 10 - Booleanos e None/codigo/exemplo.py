# Aula 10 — Booleanos (bool) e None
# Leia os comentários durante a aula para explicar o que cada linha representa.

# === 1. Booleanos (bool): verdadeiro ou falso ===
# Um booleano só pode ter dois valores possíveis: True (verdadeiro) ou False (falso).
# Regra obrigatória: sempre com a primeira letra MAIÚSCULA e SEM aspas.
# Na prática, usamos nomes que parecem perguntas de "sim ou não":
usuario_logado = True
conta_paga = False

print("Usuário logado?", usuario_logado, "| Tipo:", type(usuario_logado))
print("Conta paga?", conta_paga, "| Tipo:", type(conta_paga))


# === 2. Cuidado: True sem aspas é diferente de "True" com aspas ===
# Sem aspas, True é um valor lógico (bool).
# Com aspas, "True" vira apenas uma palavra comum de 4 letras (str).
valor_logico = True
texto_parecido = "True"
print("True sem aspas tem tipo:", type(valor_logico))
print("'True' com aspas tem tipo:", type(texto_parecido))


# === 3. O valor especial None (ausência de valor) ===
# None significa "nada", "vazio intencional" ou "ainda não foi preenchido".
# Exemplo real: um cliente começou um pedido, mas ainda não digitou nenhum cupom.
cupom_desconto = None
print("Cupom antes de aplicar:", cupom_desconto, "| Tipo:", type(cupom_desconto))

# Mais tarde no programa, o cliente informa um cupom e a variável passa a ter um texto.
cupom_desconto = "BEMVINDO10"
print("Cupom após aplicar:", cupom_desconto, "| Tipo:", type(cupom_desconto))


# === 4. Comparação importante: 0 vs "" vs None ===
# Iniciantes costumam confundir os três, mas para o Python são coisas diferentes:
# - 0 é um número inteiro real (por exemplo, saldo zerado ou 0 itens).
# - "" é um texto válido com zero letras (por exemplo, um campo de texto vazio).
# - None indica que nenhuma informação foi definida ainda.
numero_zero = 0
texto_vazio = ""
sem_valor = None

print("Valor 0 -> tipo:", type(numero_zero))
print("Texto vazio '' -> tipo:", type(texto_vazio))
print("Valor None -> tipo:", type(sem_valor))
