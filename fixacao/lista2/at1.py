peso = float(input("Insira seu peso (kg): "))
altura = float(input("Insira sua altura (m): "))

imc = peso / (altura * altura)

if imc < 18.5:
    print(f"Paciente com IMC = {imc:.2f}; paciente abaixo do peso")
elif imc >= 18.5 and imc <25:
    print(f"Paciente com IMC = {imc:.2f}; paciente com peso normal")
elif imc >= 25 and imc <30:
    print(f"Paciente com IMC = {imc:.2f}; paciente com sobrepeso")
elif imc >= 30:
    print(f"Paciente com IMC = {imc:.2f}; paciente com obesidade")
else:
    print("ERRO!!")