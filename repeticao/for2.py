# #1
maior_numero = float("-inf")
for i in range(5): 
    num = int(input(f"Digite o {i + 1} número: "))
    if num > maior_numero:
        maior_numero = num
print(f"O maior número é {maior_numero}")


#4 
lista = []
for i in range(5): 
    number = int(input(f"Digite o {i + 1} número: "))
    lista.append(number)

soma_lista = sum(lista)
media_lista = sum(lista) / len(lista)
print(f"O maior número recebido é {soma_lista}")
print(f"A média dos números recebidos é {media_lista}")

