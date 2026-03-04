print("Responda o questionário abaixo apenas com SIM ou NÃO")
print("======================================================")
respostas = [
    input("Telefonou para a vítima? ").upper(),
    input("Esteve no local do crime? ").upper(),
    input("Mora perto da vítima? ").upper(),
    input("Devia para a vítima? ").upper(),
    input("Já trabalhou com a vítima? ").upper()
]

total_sim = respostas.count("SIM")

if total_sim < 2:
    classificacao = "Inocente"
elif total_sim == 2:
    classificacao = "Suspeita"
elif total_sim ==3 or total_sim == 4:
    classificacao = "Cúmplice"
elif total_sim == 5:
    classificacao = "Assassino"
else:
    print("ERRO")
print(f"A participação da pessona no crime é de nível {total_sim}, classificando-a como provável {classificacao}")
    