nome_completo = input("Insira seu nome completo: ").upper()

total_vogais = 0
vogais = "AEIOU"

for letra in nome_completo:
    if letra in vogais:
        total_vogais +=1
    
print(f"Total de vogais contabilizadas {total_vogais}")