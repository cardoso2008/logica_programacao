valor_compra = float(input("Valor da compra: "))

if valor_compra <= 100:
    print(f"Total da compra: {valor_compra} \n Desconto(%): 0% \n Desconto(R$): R$ 00,00 \n Subtotal: {valor_compra:.2f}")
elif valor_compra > 100 and valor_compra <= 200:
    desconto = valor_compra * 0.9
    desconto_reais = valor_compra - desconto
    print(f"Total da compra: {valor_compra} \n Desconto(%): 10% \n Desconto(R$): R$ {desconto_reais:.2f} \n Subtotal {desconto:.2f}")
elif valor_compra > 200 and valor_compra <= 500:
    desconto = valor_compra * 0.8
    desconto_reais = valor_compra - desconto
    print(f"Total da compra: {valor_compra} \n Desconto(%): 20% \n Desconto(R$): R$ {desconto_reais:.2f} \n Subtotal {desconto:.2f}")
else:
    desconto = valor_compra * 0.7
    desconto_reais = valor_compra - desconto
    print(f"Total da compra: {valor_compra} \n Desconto(%): 30% \n Desconto(R$): R$ {desconto_reais:.2f} \n Subtotal {desconto:.2f}")