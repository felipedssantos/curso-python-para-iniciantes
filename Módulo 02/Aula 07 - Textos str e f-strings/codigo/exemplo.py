# Aula 07 — Textos (str) e formatação com f-strings
# Leia os comentários durante a aula para explicar cada recurso passo a passo.

# === 1. Criando textos (strings) com aspas simples, duplas e triplas ===
# Em Python, todo texto é chamado de string (abreviado como str).
# Podemos criar uma string usando aspas duplas ou aspas simples: não há diferença.
cidade = "Belo Horizonte"
aviso = 'O restaurante abre hoje.'
print("Cidade:", cidade)
print("Aviso:", aviso)

# Quando precisamos usar uma aspa dentro do próprio texto, usamos o outro tipo por fora
# para o Python não achar que o texto terminou antes da hora.
frase_com_apostrofo = "Caixa d'água cheia"
frase_com_citacao = 'Ela disse: "Estou adorando Python!"'
print("Frase 1:", frase_com_apostrofo)
print("Frase 2:", frase_com_citacao)

# Aspas triplas ("""...""") permitem escrever textos que quebram em várias linhas.
# O Python guarda exatamente as quebras de linha que você digitar aqui dentro.
bilhete = """Linha 1: Olá!
Linha 2: Este texto ocupa várias linhas.
Linha 3: Tudo dentro das aspas triplas é preservado."""
print("=== Bilhete de múltiplas linhas ===")
print(bilhete)


# === 2. Descobrindo o tipo com type() e o tamanho com len() ===
# A função type() revela qual é o tipo da informação guardada na variável.
# Para textos, o Python responde <class 'str'>.
print("Tipo da variável cidade:", type(cidade))

# A função len() (de "length", comprimento em inglês) conta quantos caracteres existem
# dentro do texto. Atenção: espaços em branco e pontuação também contam!
nome_completo = "Ana Silva"
quantidade_caracteres = len(nome_completo)
print("Quantidade de caracteres em 'Ana Silva':", quantidade_caracteres)


# === 3. Montando frases: concatenação (+) vs f-strings ===
primeiro_nome = "Ana"
cidade_natal = "Curitiba"
modulos_concluidos = 1

# Jeito antigo (concatenação com +): junta textos manualmente, mas obriga você
# a lembrar dos espaços (" ") e quebra se você tentar somar texto com número.
frase_concatenada = "Olá, " + primeiro_nome + " de " + cidade_natal + "!"
print("Frase com +:", frase_concatenada)

# Jeito moderno e recomendado (f-string):
# Colocamos a letra "f" colada antes das aspas e colocamos as variáveis entre chaves { }.
# O Python substitui cada {variavel} pelo valor dela antes de exibir na tela.
mensagem_fstring = f"Olá, {primeiro_nome}! Seja bem-vinda de {cidade_natal}."
print(mensagem_fstring)

# Vantagem gigante da f-string: ela aceita números diretamente (sem dar erro!)
# e até expressões/funções dentro das chaves, como len(primeiro_nome).
print(f"Você já concluiu {modulos_concluidos} módulo do curso.")
print(f"O nome '{primeiro_nome}' possui {len(primeiro_nome)} letras.")
