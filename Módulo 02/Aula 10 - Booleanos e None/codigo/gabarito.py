# Gabarito — Aula 10: Booleanos (bool) e None

# Exercício 1 — Perfil booleano de um aluno:
# Booleanos usam True ou False com a inicial maiúscula e sem aspas.
esta_matriculado = True
recebeu_certificado = False
modo_escuro_ativo = True

print(f"Matriculado: {esta_matriculado} | Tipo: {type(esta_matriculado)}")
print(f"Certificado: {recebeu_certificado} | Tipo: {type(recebeu_certificado)}")
print(f"Modo escuro: {modo_escuro_ativo} | Tipo: {type(modo_escuro_ativo)}")


# Exercício 2 — Campo opcional começando com None:
# Começamos com None para indicar que o telefone ainda não foi informado.
telefone_recado = None
print(f"Telefone inicial: {telefone_recado} | Tipo: {type(telefone_recado)}")

# Depois que a pessoa informa o dado, a variável passa a guardar uma string (str).
telefone_recado = "(11) 99999-0000"
print(f"Telefone preenchido: {telefone_recado} | Tipo: {type(telefone_recado)}")


# Exercício 3 — Diferenciando 0, "" e None:
tentativas = 0
observacao = ""
endereco_extra = None

print(f"Tentativas: {tentativas} | Tipo: {type(tentativas)}")
# Usamos !r ou aspas simples ao redor de {observacao} para visualizar o texto vazio ''.
print(f"Observação: '{observacao}' | Tipo: {type(observacao)}")
print(f"Endereço extra: {endereco_extra} | Tipo: {type(endereco_extra)}")
