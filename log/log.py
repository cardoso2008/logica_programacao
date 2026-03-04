def calcular_ln(x, iteracoes=100):
    if x <= 0: 
        return float('-inf') # Logaritmo de número <= 0 não existe
    
    # Constante e
    e = 2.718281828459265
    y = 0.0 
    
    for _ in range(iteracoes):
        # 'pote' representa e elevado a y (nossa tentativa atual)
        # À medida que y se aproxima do logaritmo real, e^y se aproxima de x
        pote = e**y
        
        # Aplicando o ajuste de Halley para refinar o valor de y
        # Esta fórmula corrige o erro entre o 'pote' e o valor real 'x'
        # y = y + 2 * (x - pote) / (x + pote)
        y = y + 2 * (x - pote) / (x + pote)
        
    return y

def calcular_log_mudanca_base(numero, base):
    if numero <= 0:
        return "Erro: O número deve ser maior que zero."
    if base <= 0 or base == 1:
        return "Erro: A base deve ser maior que zero e diferente de 1."

    # Aplicando a fórmula: log_base(n) = ln(n) / ln(base)
    ln_numero = calcular_ln(numero)
    ln_base = calcular_ln(base)
    
    return ln_numero / ln_base

# Fluxo de entrada
try:
    num = float(input("Digite o número (a): "))
    b = float(input("Digite a base (b): "))
    
    resultado = calcular_log_mudanca_base(num, b)
    
    if isinstance(resultado, str):
        print(resultado)
    else:
        print(f"ln({num}) ≈ {calcular_ln(num):.6f}")
        print(f"ln({b}) ≈ {calcular_ln(b):.6f}")
        print(f"Resultado final (ln(a)/ln(b)): {resultado:.3f}")
except ValueError:
    print("Por favor, insira valores numéricos válidos.")
