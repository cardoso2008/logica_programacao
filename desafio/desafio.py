################ TAXAS ################
taxa_tesouro_selic = 0.1510
taxa_fundo_imobiliarios = 0.19
taxa_acoes_tecnologia = 0.36
taxa_administracao = 0.0020

################ DADOS CLIENTES ################
nome = input("Digite seu nome: ").upper()
renda = float(input(f"{nome}, qual é sua renda mensal? "))
gasto = float(input(f"{nome}, qual é seu gasto mensal? "))
perfil = int(input(f"{nome}, de 0 a 10, qual aberto ao risco você está? "))
reserva = input(f"{nome}, você possui alguma reserva de emergência? ").upper()

if gasto > renda:
    print(f"{nome}, indentificamos que seus gastos são maiores que sua renda. Recomendamos uma reogarganização financeira.")

elif reserva == "SIM":
    valor_reserva = float(input(f"Ótimo {nome}! Quanto você tem guardado? "))
    if valor_reserva >= renda * 6: 
        print(f"Execelente! Sua reserva de segurança é apropriada para sua renda mensal.")
        opcao_investimento = input(f"Agora, queremos saber se você possui interrese em aplicar parte de sua renda em outros investimentos (sim ou não)? ").upper()

        ################ SERVIÇO DE INVESTIMENTOS ################
        if opcao_investimento == "SIM":

            ###Conservador###
            if perfil <=3:
                print(f"Perfeito {nome}, com base no seu perfil recomendados a aplicação no Tesouro SELIC. Abaixo estão alguns detalhes técnicos: \n Juro anual: {taxa_tesouro_selic * 100}% \nTaxa de administração: {taxa_administracao * 100}% \nVencimento: 2029")

                opcao_simulacao = input("Gostou? Vamos fazer uma simulação de aplicação? ").upper()

                if opcao_simulacao == "SIM":
                    valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))
                    while valor_aplicacao > renda:
                        print("Sua aplicação não pode ser maior que sua renda mensal.")
                        valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))

                    tempo_anos = int(input("Por quantos anos você planeja manter essa aplicação? "))
                    ################ CÁLCULOS DE RENTABILIDADE ################
                    montante_bruto = valor_aplicacao * (1 + (taxa_tesouro_selic)) ** tempo_anos
                    rendimento = montante_bruto - valor_aplicacao
                    custo_adm = rendimento * taxa_administracao
                    montante_liquido = montante_bruto - custo_adm

                    ###Impressão#####
                    print(f"{nome}, esses são os rendimentos estimados para este investimento: \nMontante bruto: R$ {montante_bruto:.2f}\n Rendimento: R$ {rendimento:.2f}\nCusto de administração: R$ {custo_adm:.2f} \nMontante Líquido R$ {montante_liquido:.2f}")

                    opcao_aportar = input(f"{nome}, vamos aportar? ").upper()
                    if opcao_aportar == "SIM":
                        print(f"Realizando aporte de {valor_aplicacao}... \n Concluído!")
                    else: 
                        print(f"Ok {nome}! Caso mude de ideia, volte aqui.")
                else: 
                    print(f"Ok {nome}! Caso mude de ideia, volte aqui.")

            ###Moderado###
            if perfil >= 4 and perfil <= 7:
                print(f"Perfeito {nome}, com base no seu perfil recomendados a aplicação em Funcos Imobiliários. Abaixo estão alguns detalhes técnicos: \n Juro anual: {taxa_fundo_imobiliarios * 100}% \nTaxa de administração: {taxa_administracao * 100}% \nVencimento: 2032")

                opcao_simulacao = input("Gostou? Vamos fazer uma simulação de aplicação? ").upper()

                if opcao_simulacao == "SIM":
                    valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))
                    while valor_aplicacao > renda:
                        print("Sua aplicação não pode ser maior que sua renda mensal.")
                        valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))

                    tempo_anos = int(input("Por quantos anos você planeja manter essa aplicação? "))
                    ################ CÁLCULOS DE RENTABILIDADE ################
                    montante_bruto = valor_aplicacao * (1 + (taxa_fundo_imobiliarios)) ** tempo_anos
                    rendimento = montante_bruto - valor_aplicacao
                    custo_adm = rendimento * taxa_administracao
                    montante_liquido = montante_bruto - custo_adm

                    ###Impressão#####
                    print(f"{nome}, esses são os rendimentos estimados para este investimento: \nMontante bruto: R$ {montante_bruto:.2f}\n Rendimento: R$ {rendimento:.2f}\nCusto de administração: R$ {custo_adm:.2f} \nMontante Líquido R$ {montante_liquido:.2f}")

                    opcao_aportar = input(f"{nome}, vamos aportar? ").upper()
                    if opcao_aportar == "SIM":
                        print(f"Realizando aporte de {valor_aplicacao}... \n Concluído!")
                    else: 
                        print(f"Ok {nome}! Caso mude de ideia, volte aqui.")
                else: 
                    print(f"Ok {nome}! Caso mude de ideia, volte aqui.")

             ###Agressivo###
            if perfil > 7:
                print(f"Perfeito {nome}, com base no seu perfil recomendados a aplicação em Ações de Tecnologia. Abaixo estão alguns detalhes técnicos: \n Juro anual: {taxa_acoes_tecnologia * 100}% \nTaxa de administração: {taxa_administracao * 100}% \nVencimento: 2036")

                opcao_simulacao = input("Gostou? Vamos fazer uma simulação de aplicação? ").upper()

                if opcao_simulacao == "SIM":
                    valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))
                    while valor_aplicacao > renda:
                        print("Sua aplicação não pode ser maior que sua renda mensal.")
                        valor_aplicacao = float(input(f"{nome}, qual aporte você deseja realizar? "))

                    tempo_anos = int(input("Por quantos anos você planeja manter essa aplicação? "))
                    ################ CÁLCULOS DE RENTABILIDADE ################
                    montante_bruto = valor_aplicacao * (1 + (taxa_acoes_tecnologia)) ** tempo_anos
                    rendimento = montante_bruto - valor_aplicacao
                    custo_adm = rendimento * taxa_administracao
                    montante_liquido = montante_bruto - custo_adm

                    ###Impressão#####
                    print(f"{nome}, esses são os rendimentos estimados para este investimento: \nMontante bruto: R$ {montante_bruto:.2f}\n Rendimento: R$ {rendimento:.2f}\nCusto de administração: R$ {custo_adm:.2f} \nMontante Líquido R$ {montante_liquido:.2f}")

                    opcao_aportar = input(f"{nome}, vamos aportar? ").upper()
                    if opcao_aportar == "SIM":
                        print(f"Realizando aporte de {valor_aplicacao}... \n Concluído!")
                    else: 
                        print(f"Ok {nome}! Caso mude de ideia, volte aqui.")
                else: 
                    print(f"Ok {nome}! Caso mude de ideia, volte aqui.")

        elif opcao_investimento == "NÃO":
            print(f"Ok {nome}! Caso mude de ideia, volte aqui.")

    else:
        print(f"Certo. {nome}, avaliamos aqui e recomendamos você fazer mais aplicações em sua reserva de segurança. O recomendado por nossos especialistas é possuir o valor de {renda * 6}.")
elif reserva == "NÃO":
            print(f"Certo. {nome}, recomendamos você fazer aplicações em uma reserva de segurança. O recomendado por nossos especialistas é possuir o valor de {renda * 6}.")
else:
     print("Insira um valor válido")