nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))
nota3 = float(input("Digite a nota 3: "))
freq = float(input("Insira a frequência do aluno (%) "))

media = (nota1 + nota2 + nota3) / 3

if media >= 7 and freq >=75:
    print("ALUNO APROVADO")
else:
    print("ALUNO REPROVADO")