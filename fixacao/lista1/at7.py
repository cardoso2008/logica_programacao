idade = int(input("Qual é a sua idade? "))

if idade < 5:
    print("Não autorizado")
elif idade >= 5 and idade <= 12:
    print("Nadador infantil")
elif idade >= 13 and idade <= 17:
    print("Nadador juvenil")
elif idade >= 18:
    print("Nadador adulto")