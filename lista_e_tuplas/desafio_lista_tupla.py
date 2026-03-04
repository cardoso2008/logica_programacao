vendas_brutas = [(101, "Monitor", 5, 1200.0), (102, "Mouse", 50, 80.0), (103,
"Teclado", 8, 150.0), (104, "Case", 3, 50.0)]

estoque_baixo = [item for item in vendas_brutas if item[2] < 10]
valor_total = sum(item[2] * item[3] for item in vendas_brutas)

#Atualizando os valores
reajuste = 1.10
vendas_atualizadas = [(id, nome, qtd, (preco * reajuste)) for id, nome, qtd, preco in vendas_brutas]

print(f"Inventário: {vendas_brutas}")
print(f"Estoque Baixo: {estoque_baixo}")
print(f"Valor do inventário: R$ {valor_total:.2f}")
print(f"Inventário atualizado: {vendas_atualizadas}")