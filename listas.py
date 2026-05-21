lista_vendas = [100, 50, 1000, 800, 25]
# toda lista é separada por colchetes
# não é comum termos valores diferentes na lista
# por exemplo, número e texto

# selecionar um elemento da lista:
print(lista_vendas[0])
#-1, -2 (..) valores negativos representam a lista de trás pra frente

#tamanho da lista
print(len(lista_vendas))

#somar todos os itens da lista
print(sum(lista_vendas))

# é possível adicionar uma variável para mostrar o total/soma de vendas
soma_das_vendas = sum(lista_vendas)
print(soma_das_vendas)

# máximo, mínimo e média
print(max(lista_vendas))
print(min(lista_vendas))
# no python ñ há uma função nativa para médias
# total dos numeros / tamanho da lista:
print(soma_das_vendas / len(lista_vendas))
# para evitar a repetição de 'lista_vendas', pode se criar uma variável da quantidade de itens:
# qtde_vendas = len(lista_vendas)

# encontrar um elemento/posição dele na lista
# verificar se tem esse elemento na lista:
print(1000 in lista_vendas)
lista_produtos = ["beach room", "superior", "suite", "standard"]
print('superior' in lista_produtos)

# verificar posição do elemento na lista:
posicao = lista_produtos.index("superior")
print(posicao)

# editar um item da lista
lista_precos = [2100, 1800, 2300, 1500]
# aumentar 10% do primeiro item
print(lista_precos[0])
novo_preco_superior = lista_precos[0] *1.1
lista_precos[0] = novo_preco_superior

# remover um item da lista
# remove
# lista_produtos.remove("beach room")
# pop
# listas_produtos.pop(-1)
item_removido = lista_produtos.pop(-1)
print(item_removido)

# adicionar um item na lista
# append - sempre adiciona 1 item/concatena no final da lista
lista_produtos.append("suite beach")
print(lista_produtos)

# junta outros itens na lista, separados 
lista2_produtos = ["safari", "palmital", "catamara", "boliche"]
lista_produtos.extend(lista2_produtos)
print(lista_produtos)

# inserir um item em uma posição específica
lista_produtos.insert(0, "bike")
print(lista_produtos)

# contar quantas vezes um item aparece na lista
(print(lista_produtos.count("safari")))

# ordenar uma lista
lista_produtos.sort() # ordem crescente ou alfabética
lista_produtos.sort(reverse=True) # ordem inversa
# **ao embaralhar as listas, os valores dos itens podem mudar, causando problemas
#                         