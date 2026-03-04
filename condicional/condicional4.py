salario_base = float(input("Salário do colaborador: "))

if salario_base <=280:
    percentual = 1.20
elif salario_base >280 and salario_base <= 700:
    percentual = 1.15
elif salario_base >700 and salario_base <= 1500:
    percentual = 1.10
elif salario_base >1500:
    percentual = 1.05
else:
    print("ERRO!")

novo_salario = salario_base * percentual
diferenca = novo_salario - salario_base

print(f"O colaborador possuia o salário base de R${salario_base:.2f}, um aumento de {(percentual - 1) * 100:.2f}%, portanto está recebendo R${novo_salario:.2f}, ou seja, um aumento de R${diferenca:.2f}")