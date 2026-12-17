# Aula 11 — Entrada de dados com input() e conversão de tipos (int, float, str)
# Leia os comentários durante a aula para explicar cada passo enquanto interage no terminal.

# === 1. Lendo texto com input() ===
# A função input() mostra uma mensagem na tela, PAUSA o programa e espera
# o usuário digitar algo e apertar Enter.
# Dica visual: deixe um espaço depois dos dois-pontos (": ") para não grudar o texto.
nome = input("Digite seu nome: ")

# Regra fundamental do Python: o input() SEMPRE devolve um texto (str).
print(f"Olá, {nome}! Tipo recebido pelo input(): {type(nome)}")


# === 2. O erro clássico: somar resultados de input() sem converter ===
# Mesmo quando a pessoa digita 10 e 20, o input() guarda os textos "10" e "20".
numero_1_texto = input("Digite o primeiro número inteiro: ")
numero_2_texto = input("Digite o segundo número inteiro: ")

# Como são textos (str), o sinal "+" apenas gruda "10" com "20", gerando "1020"!
print("Sem converter, '+' apenas gruda os textos:", numero_1_texto + numero_2_texto)

# Para somar de verdade, convertemos cada texto para inteiro usando int().
soma_real = int(numero_1_texto) + int(numero_2_texto)
print("Convertendo com int(), a soma real é:", soma_real)


# === 3. Convertendo para int e float (2 passos vs 1 passo) ===
# Forma em 2 passos (ótima para enxergar o que está acontecendo):
# primeiro lemos como texto, depois convertemos para inteiro.
idade_texto = input("Digite sua idade: ")
idade = int(idade_texto)
print(f"Ano que vem você terá {idade + 1} anos.")

# Forma direta (muito comum no dia a dia): já colocamos o input() direto
# dentro de float(), convertendo para número decimal assim que o usuário aperta Enter.
preco = float(input("Digite o preço do produto (use ponto, ex: 49.90): "))
preco_com_desconto = preco * 0.90
print(f"Com 10% de desconto: R$ {preco_com_desconto:.2f}")


# === 4. Convertendo número para texto com str() ===
# Às vezes precisamos fazer o caminho inverso: transformar um número em texto.
# Exemplo: descobrir quantos dígitos tem um código numérico usando len().
codigo_pedido = 4821
codigo_texto = str(codigo_pedido)
print(f"Código em texto: '{codigo_texto}' | Quantidade de dígitos: {len(codigo_texto)}")
