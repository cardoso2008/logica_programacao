total_preco = 0
quantidade_produtos = 0

opcao = input("Deseja cadastar uma compra? ").upper()
while opcao == "SIM":
    valor_produto = float(input("Digite o valor do produto: "))
    if valor_produto > 0:
        total_preco += valor_produto   
        quantidade_produtos += 1
    else:
        print("Valor inválido, digite novamente")
    opcao = input("Deseja cadastar uma nova compra? ").upper()
    
if quantidade_produtos > 0:
    forma_pagamento = int(input("Qual é a forma de pagamento desejado, 1/dinheiro 2/cartão? "))
    if forma_pagamento == 1:
        total_preco_com_desconto = total_preco * 0.95

        media_sem_desconto = total_preco / quantidade_produtos
        media_com_desconto = total_preco_com_desconto / quantidade_produtos
        print(f"Total da compra sem desconto: R$ {total_preco:.2f} \nTotal da compra com desconto R$ {total_preco_com_desconto:.2f} \nQuantidade de itens: {quantidade_produtos} \nMédia sem desconto: R$ {media_sem_desconto:.2f} \nMédia com desconto R$ {media_com_desconto}")
    if forma_pagamento == 2: 
        media_sem_desconto = total_preco / quantidade_produtos
        print(f"Total da compra: R$ {total_preco:.2f} \nQuantidade de itens: {quantidade_produtos} \nMédia dos produtos: R$ {media_sem_desconto:.2f}")
else:
    print(f"Nenhum produto cadastrado.")