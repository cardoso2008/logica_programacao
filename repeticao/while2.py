ano = 1995
salario = float(input("Insira seu salário: "))
aumento = 0.015

while ano < 2026:
    salario += salario * aumento
    ano += 1
    aumento += aumento 
    print(f"ANO: {ano} \nSALÁRIO: R${salario:.2f} \nAUMENTO: {aumento * 100:.2f}% \n==============================================")