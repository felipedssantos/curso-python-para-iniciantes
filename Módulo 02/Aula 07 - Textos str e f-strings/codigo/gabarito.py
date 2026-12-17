# Gabarito — Aula 07: Textos (str) e formatação com f-strings

# Exercício 1 — Apresentação com f-string:
# Textos ficam entre aspas (str) e números inteiros ficam sem aspas (int).
nome = "Rafael"
profissao = "Analista"
anos_experiencia = 3

# A letra "f" antes das aspas permite encaixar qualquer variável entre { }.
print(f"Olá! Meu nome é {nome}, trabalho como {profissao} e tenho {anos_experiencia} anos de experiência.")


# Exercício 2 — Medindo o tamanho de um texto com len():
nome_completo = "Carla Mendes"
# len(nome_completo) retorna 12 (11 letras + 1 espaço no meio).
print(f"O nome '{nome_completo}' tem {len(nome_completo)} caracteres (contando o espaço).")


# Exercício 3 — Cartão de pedido com várias linhas (f"""..."""):
cliente = "João Pedro"
produto = "Caderno Python"
quantidade = 2

# Podemos combinar "f" com aspas triplas para formatar textos de várias linhas!
resumo_pedido = f"""--- Resumo do Pedido ---
Cliente: {cliente}
Item: {produto} ({quantidade} unidades)"""

print(resumo_pedido)
