inicio = int(input("Digite o primeiro número: ")) +1
fim = int(input("Digite o ultimo número: ")) - 1
passo = 1

for i in range(inicio, fim + passo, passo):
    print(i, end="\n")