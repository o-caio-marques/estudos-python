faturamento = input("Preencha o faturamento (apenas números):")
faturamento = faturamento.replace("R$", "").replace(",", ".") # substitui o R$ por um valor vazio; substitui vírgula por ponto
faturamento = float(faturamento) # transforma o "texto 15000" em número
custo = input("Preencha o custo (apenas números):")
custo = custo.replace("R$", "").replace(",", ".")
custo = float(custo)
lucro = faturamento - custo
lucro = float(lucro)
print(f"O lucro é de R${lucro:.2f}")
# em regra, todo valor do input vem como texto
# logo, se eu misturar texto (input) com o valor custo, por exemplo (número), o python não vai interpretar
# se eu somar vendas do dia, por exemplo
# vendas_dia1 = input("Vendas dia 1:")
# vendas_dia2 = input("Vendas dia 2:")
# ele irá concatenar os valores, não somar.
# o correto seria atribuir float aos valores, por exemplo:

vendas_dia1 = float(input("Vendas do dia 1:").replace("R$", "").replace(",", "."))
vendas_dia2 = float(input("Vendas do dia 2:").replace("R$", "").replace(",", "."))
vendas_total = float(vendas_dia1 + vendas_dia2)

print (f"O valor de vendas é de R${vendas_total:.2f}")