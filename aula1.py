faturamento = 1000
custo = 600

lucro = faturamento - custo
# formatação 1:
mensagem = 'O lucro foi de ' + str(lucro) + ', e o faturamento foi de ' + str(faturamento)

# outra formatação:
mensagem2 = f"O lucro foi de R${lucro} e o faturamento foi de R${faturamento}"

print(mensagem2)

# exemplo de quebra de textos:
email = "EMAIL_FALSO@gmail.com"

# para armazenar dados, não é interessante guardar da mesma forma que o usuário escreveu (letra maiúscula, espaços antes ou depois)
# tonar tudo minúsculo, padronizado:
# print(email.lower())

#retirar espaços:
# print(email.strip())

# isso são funções de textos, não edições de variáveis
# para editar a variável, deveria ser:
email = email.lower()
email = email.strip()

print (f'O email informado pelo usuário é {email}')

# tamanho de um texto: print(len(variavel))
print(f'O email tem {len(email)} caracteres')

# posição: variavel.find("")
posicao = email.find("@")
print(f"a posição do @ é no caracter {email.find("@")}")
# importante para pegar pedaços do texto. ex: servidor do email
# são utilizadas chaves para localizar a parte do texto
# os dois pontos (:) significam "até"
print(f"o servidor do email é {email[12:]}")

# trocar um pedaço do texto:
novo_email = email.replace("gmail.com", "outlook.com.br")
print(novo_email)
# ele é trocado todas as vezes que o texto aparecer
# em caso de trocar X vezes, é só incluir o número. exemplo:
# novo_email = email.replace("gmail.com", "outlook.com.br", 4)

# alterar letras do texto para maiúscula:
nome = "caio marques"
nome = nome.capitalize()
print(nome)
# **somente a primeira letra das palavras: .capitalize
nome = nome.title()
# **primeiras letras das palavras: .title
print(nome)
# tudo em caps lock: .upper
nome = nome.upper()
print(nome)

# formatação numérica
# , é um separador de milhar
# . não é interpretado pelo python como um separador
# ** estudar em outra aula a parte


