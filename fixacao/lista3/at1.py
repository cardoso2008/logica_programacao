saldo = 1000
checkpoint = saldo

print(checkpoint is saldo) #is aponta para o local de memória

nome_auditor = input("Nome do auditor: ")
caracteres_proibidos = "*#%"

for simbolo in caracteres_proibidos:
    while simbolo in nome_auditor:
        print("Nome inválido")
        nome_auditor = input("Nome do auditor: ")

for i in range(4): 
    print("Insira os valores com o sinal '+' ou '-'")
    valor_transacao = float(input(f"Insira os valor da transaçao {i + 1}: "))

    if valor_transacao < 0 and abs(valor_transacao) > saldo:
        print("Saldo insuficiente para estas operações. Transação ignorada.")

    elif valor_transacao > 500:
        print("ALERTA! Transação de alto valor.")
        opcao = int(input("Confirmar operação? \n1/sim \n2/não: "))
        if opcao == 1:
            saldo += valor_transacao
        else: 
            print("Faça novamente suas transações!")
            break

    else:
        saldo += valor_transacao
        print(f"Transação realizada com sucesso!")

print(f"SALDO: {saldo}")
print(checkpoint is saldo) #ATENÇÃO para a diferença de `==` e `is`