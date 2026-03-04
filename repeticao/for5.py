inicio = 1000
fim = 2000
passo = 1

for i in range(inicio, fim + passo, passo):

    if (i % 11 == 2):
        print(i, end="\n")