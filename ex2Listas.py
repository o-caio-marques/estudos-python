# Cria um programa que pede pro usuário digitar 5 vendas uma por uma,
# armazena numa lista, 
# e no final printa o total, a maior venda, a menor venda e a média.
#Isso vai usar input, lista, append, e os métodos de cálculo tudo junto.

v1 = float(input("Digite a venda 1:").replace("R$", "").replace(",", "."))
v2 = float(input("Digite a venda 2:").replace("R$", "").replace(",", "."))
v3 = float(input("Digite a venda 3:").replace("R$", "").replace(",", "."))
v4 = float(input("Digite a venda 4:").replace("R$", "").replace(",", "."))
v5 = float(input("Digite a venda 5:").replace("R$", "").replace(",", "."))

lista_vendas = [v1, v2, v3, v4, v5]
total_vendas = float(v1 + v2 + v3 + v4 + v5)

print(f"O total de vendas foi R${total_vendas:.2f},")

print(f"A maior venda foi de R${max(lista_vendas)},")
print(f"A menor venda foi de R${min(lista_vendas)}")

media_vendas = total_vendas / len(lista_vendas)
print(f"e a média é {media_vendas:.2f}")
