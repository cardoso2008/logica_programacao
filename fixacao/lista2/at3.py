saldo = 500

opcao = int(input("Selecione o que deseja fazer: \n1/ver saldo \n2/depósito \n3/sacar \n4/sair \nESCOLHA: "))

while opcao != 4:
    if opcao == 1:
        print(f"SALDO: {saldo}")
        opcao = int(input("Selecione o que deseja fazer: \n1/ver saldo \n2/depósito \n3/sacar \n4/sair \nESCOLHA: "))
    if opcao == 2:
        valor_deposito = float(input("Digite o valor que deseja depositar: "))
        print(f"Depositando valor de {valor_deposito}...")
        saldo += valor_deposito
        print(f"SALDO: {saldo}")

        opcao = int(input("Selecione o que deseja fazer: \n1/ver saldo \n2/depósito \n3/sacar \n4/sair \nESCOLHA: "))
    if opcao == 3:
        valor_saque= float(input("Digite o valor que deseja sacar: "))
        print(f"Sacando valor de {valor_saque}...")
        saldo -= valor_saque
        print(f"SALDO: {saldo}")
        opcao = int(input("Selecione o que deseja fazer: \n1/ver saldo \n2/depósito \n3/sacar \n4/sair \nESCOLHA: "))
    if opcao >4 or opcao < 1:
        print("Opção inválida")
        opcao = int(input("Selecione o que deseja fazer: \n1/ver saldo \n2/depósito \n3/sacar \n4/sair \nESCOLHA: "))

print("Obrigado. Volte sempre!!")
