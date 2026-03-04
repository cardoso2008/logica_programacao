precos = [102.50, 98.20, 110.00]
print(precos)
precos.append(105.40)
print(precos)
precos.extend([99.20, 85.33]) # Junta as listas
print(precos)

posicao = precos.index(98.20)
print(posicao) #BOM PARA UTILIZAR O POP

teste = [9, 5, 16, 10.10, 9.90, 10]
teste.sort()
print(teste) 