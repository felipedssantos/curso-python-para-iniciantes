# Gabarito — Aula 06: Variáveis e padrão de nomes (snake_case)

# Exercício 1 — Ficha pessoal:
# Guardamos textos entre aspas e números inteiros sem aspas, tudo em snake_case.
nome_completo = "Marina Costa"
idade = 27
objetivo_com_python = "Automatizar planilhas no trabalho"

# Exibimos um rótulo em texto seguido da variável (sem aspas) separada por vírgula.
print("Nome:", nome_completo)
print("Idade:", idade)
print("Objetivo:", objetivo_com_python)


# Exercício 2 — Atualizando uma variável:
# Primeiro guardamos 100 em saldo_pontos e mostramos o valor inicial.
saldo_pontos = 100
print("Saldo inicial:", saldo_pontos)

# Ao atribuir um novo valor à mesma variável, o antigo é substituído por 250.
saldo_pontos = 250
print("Saldo atualizado:", saldo_pontos)


# Exercício 3 — Corrigindo nomes ruins para snake_case:
# - "Nome Do Produto" tinha espaços e maiúsculas -> nome_do_produto
# - "precoFinal" estava em camelCase -> preco_final
# - "2_estoque" começava com número (inválido!) -> estoque_disponivel (ou quantidade_estoque)
nome_do_produto = "Teclado Mecânico"
preco_final = 299.90
estoque_disponivel = 15

print("Produto:", nome_do_produto)
print("Preço final:", preco_final)
print("Estoque disponível:", estoque_disponivel)
