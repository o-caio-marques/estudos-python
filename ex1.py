# Exercício 1

nome = "Caio Marques"
email = "EmailFalsoDoCaio@gmail.com"

# 1 - descubra o servidor do email
email = email.lower()
email = email.strip()

posicao_arroba = email.find("@")
servidor = email[posicao_arroba+1:]

print(f"o servidor do email é {servidor}")

# 2 - descubra o primeiro nome do usuário
posicao_espaco = nome.find(" ")
primeiro_nome = nome[0:posicao_espaco]

print(f"o primeiro nome é {primeiro_nome}")


# 3 - crie uma mensagem personalizada:
# "Usuário X foi cadastrado com sucesso no e-mail Y"

print(f'O usuário {primeiro_nome} foi cadastrado com sucesso no e-mail {email} ')