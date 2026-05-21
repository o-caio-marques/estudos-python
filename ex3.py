#Cria um programa que pede a nota de um aluno e imprime:

#"Bem aprovado" se a nota for 9 ou acima
#"Aprovado" se for entre 6 e 8.9
#"Recuperação" se for entre 4 e 5.9
#"Reprovado" se for abaixo de 4

nota = input("Insira a nota: ")
nota = float(nota)

if nota >= 9:    
    print("Bem aprovado")
elif nota >=6 and nota <=8.9:
    print("Aprovado")
elif nota >=4 and nota <=5.9:
    print('Recuperação')
elif nota <4:
    print('Reprovado')
git add .
git commit -m "aula 4 - condicionais"
git push