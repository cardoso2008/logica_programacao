numero = float(input("Digite um número: "))

positivo = numero > 0
negativo = numero < 0
nulo = numero == 0
print("Positivo" * positivo + "Negativo" * negativo + "Nulo" * nulo)

par = numero % 2 == 0
impar = numero % 2 != 0
print("Par" * par + "Ímpar" * impar)