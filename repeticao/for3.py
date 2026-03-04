#OUTRO JEITO do Q4
soma = 0 
repetir = 5

x= len(range(repetir))
for i in range(repetir):
    num = float(input(f"Digite o {i+1} número: "))
    soma += num

media = (soma / x)

print(f"\n Soma total: {soma}")
print(f"Média dos numeros: {media}")