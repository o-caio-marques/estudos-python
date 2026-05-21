# IF  if condicao/comparação
# o que eu quero que aconteça se a condição for verdadeira

# ELSE - condição contrária
# se o if for false, aplica-se o else

# não se pode ter else sem if

faturamento = 1000
custo = 600

lucro = faturamento - custo

if lucro >= 0:
    print("lucro de", lucro)
else:
    print("prejuizo de", lucro)

# Exemplo 1: lista de produtos
#produtos = ["standard", "superior", "beach room"]
#novo_produto = input("Digite o nome do produto:")

#if novo_produto in produtos:
#    print("Produto já existente")
#else:
#    print(f"{novo_produto} cadastrado com sucesso")
#    produtos.append(novo_produto)

#print(produtos)

# Exemplo 2: bônus dos funcionários
vendas = 15500

if vendas >= 15000:
    bonus = 500
else:
    if vendas >= 5000:
        bonus = 100
# ou elif vendas >= 5000
#          bonus = 100
    else:
        bonus = 0

print(f"Bônus das vendas: {bonus}")

# só ganha bônus se as vendas totais da empresa
# forem maiores do que 100.000

vendas_empresa = 200000
meta_empresa = 100000
vendas_funcionario = 11000

if vendas_funcionario >= 15000:
    if vendas_empresa >= meta_empresa:
        bonus = 500
# ou
# if vendas_funcionario >= 15000 and vendas_empresa >= meta_empresa:
#     bonus = 500
# elif vendas_funcionario >= 5000 and vendas_empresa >= meta_empresa:
#       bonus = 100
# else:
#   bonus = 0
elif vendas_funcionario >= 5000 and vendas_empresa >= meta_empresa:
        bonus = 100
print(f"o bônus é de: {bonus}")
