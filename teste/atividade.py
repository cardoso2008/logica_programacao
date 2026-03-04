#A1
import pandas as pd

dados = [10, 8, 6, 9]

media = pd.Series(dados).mean()

print(f"A média é: {media}")

#A2
base_retangulo = float(input('Digite a base do retângulo: '))
altura_retangulo = float(input('Digite a altura do retângulo: '))

if base_retangulo == altura_retangulo:
    print('Isso é um quadrado. NÃO é um retângulo.')

else: 
    perimetro = (base_retangulo + altura_retangulo) * 2
    area = base_retangulo * altura_retangulo

    print(f'O retângulo possui perímetro de {perimetro} e área de {area}')

#A3
estatura_metros = float(input("Altura (m) do paciente: "))
peso_kg = float(input("Massa (kg) do paciente: "))

imc = peso_kg / (estatura_metros * estatura_metros)

print(f'O IMC do paciente é: {imc:.2f}')

if imc < 18.5: 
    print('Seu peso está abaixo do ideal')
elif imc >= 18.5 and imc < 25:
    print('Seu peso está ideal')
elif imc >= 25 and imc < 30:
    print("Sobrepeso")
elif imc >= 30 and imc < 35:
    print("Obesidade grau I")
elif imc >= 35 and imc < 40:
    print("Obesidade grau II")
elif imc >= 40:
    print("Obesidade grau III")
else:
    print('ERRO')