
print(f"\n-------TECHINVEST-------")

while True: #Talvez não fosse necessário usar mas gostaria de usar grande parte dos tópicos ensinados em aula e treinar também.
    answer = str(input(f"\nOlá, sou o Prime, o primeiro robô-analista da TechInvest\nque vai te fazer chegar na sua melhor versão financeira. \nPara isso precisaremos de algumas informações, digite 'Sim' para começarmos.\n"))
    options = ['sim','SIM', 'Sim','s', 'S']
    if answer in options:
        user = str(input("Cadastre um nome de usuário: "))
        renda = float(input("Informe sua renda mensal: "))
        gasto = float(input("Informe seu gasto mensal: "))
        coragem = float(input("Em um intervalo de 1 a 10, qual o seu nível de coragem: "))
    else:
        print("Não é tarde para se tornar sua melhor versão. Invista conosco.")
        break

    save = (renda - gasto)/renda
    reserva = (renda - gasto)
    ideal = gasto * 6
    falta = (ideal - reserva)

    if (save * 100) < 0:
        "Emergência Financeira"
        emergency = int(input(f"\n{user}, identificamos que sua situação atual pode apresentar risco.\nO que você prefere?\n(1) Organizar minhas finanças primeiro\n(2) Investir mesmo assim\n"))
        if emergency == 1: 
            print(f"\nSua reserva atual é de R${reserva}\nSua reserva ideal é de R${ideal}.\n Faltam R${falta} para sua reserva ideal. Para isso aconselhamos que:\n- Cortar 10–20% de despesas variáveis\n-Suspender gastos não essenciais\n- Renegociar dívidas")
            stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem < 4:
            print(f"Aconselhamos a investir em Tesouro Direto. Com o investimento máximo de 5% da sua renda.\nValor a investir: R${renda * 0.05}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_selic = ((renda * 0.05) * (anos + 0.13)**anos) #Juros Composto
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com 5% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.05) * (anos + 0.12)**anos) #Juros Composto
                print(f"Investindo em {anos} ano(s) em Tesouro IPCA com 5% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem >= 4 and coragem <= 7:
            print(f"Aconselhamos a investir em Fundos Imobiliários. Com o investimento máximo de 5% da sua renda.\nValor a investir: R${renda * 0.05}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_fii = ((renda * 0.05) * (anos + 0.15)**anos) #Juros Composto
                print(f"\nInvestindo em {anos} ano(s) em FII com 5% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem > 7:
            print(f"Aconselhamos a investir em Ações de Tecnologia. Com o investimento máximo de 5% da sua renda.\nValor a investir: R${renda * 0.05}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_tech = ((renda * 0.05) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com 5% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
    elif (save * 100) >=0 and (save *100) <10:
        "Zona de Risco"
        emergency = int(input(f"\n{user}, identificamos que sua situação atual pode apresentar risco.\nO que você prefere?\n(1) Organizar minhas finanças primeiro\n(2) Investir mesmo assim\n"))
        if emergency == 1:
            print(f"\nSua reserva ideal é de R${ideal}.\n Faltam R${falta} para sua reserva ideal. Para isso aconselhamos que:\n- Cortar 10–20% de despesas variáveis\n-Suspender gastos não essenciais\n- Renegociar dívidas")
            stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem < 4:
            print(f"Aconselhamos a investir em Tesouro Direto. Com o investimento de 5 a 8% da sua renda.\nValor mínimo a investir: R${renda * 0.05}\nValor máximo a investir: R${renda * 0.08}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_selic = ((renda * 0.05) * (anos + 0.13)**anos) #Juros Composto
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com mínimo de 5% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.05) * (anos + 0.12)**anos) #Juros Composto
                print(f"Investindo em {anos} ano(s) em Tesouro IPCA com mínimo de 5% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
            for futuro in range(1):
                futuro_selic = ((renda * 0.08) * (anos + 0.13)**anos) #Juros Composto
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com máximo de 8% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.08) * (anos + 0.12)**anos) #Juros Composto
                print(f"Investindo em {anos} ano(s) em Tesouro IPCA com máximo de 8% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem >= 4 and coragem <= 7:
            print(f"Aconselhamos a investir em Fundos Imboliários. Com o investimento de 5 a 8% da sua renda.\nValor mínimo a investir: R${renda * 0.05}\nValor máximo a investir: R${renda * 0.08}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_fii = ((renda * 0.05) * (anos + 0.15)**anos)
                print(f"\nInvestindo em {anos} ano(s) em FII com mínimo de 5% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
            for futuro in range(1):
                futuro_fii = ((renda * 0.08) * (anos + 0.15)**anos)
                print(f"\nInvestindo em {anos} ano(s) em FII com máximo de 8% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif emergency == 2 and coragem > 7:
            print(f"Aconselhamos a investir em Ações de Tecnologia. Com o investimento de 5 a 8% da sua renda.\nValor mínimo a investir: R${renda * 0.05}\nValor máximo a investir: R${renda * 0.08}\nPara proteger você, limitamos seu investimento a um valor simbólico até que seu orçamento esteja positivo.")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_tech = ((renda * 0.05) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com mínimo de 5% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
            for futuro in range(1):
                futuro_tech = ((renda * 0.08) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com máximo de 8% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
    elif (save * 100) >=10 and (save * 100) <30:
        "Estável"
        if coragem < 4:
            print(f"Aconselhamos a investir em Tesouro Direto. Com o investimento de 10 a 20% da sua renda.\nValor mínimo a investir: R${renda * 0.10}\nValor máximo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_selic = ((renda * 0.10) * (anos + 0.13)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com mínimo de 10% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_selic = ((renda * 0.20) * (anos + 0.13)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com máximo de 20% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.10) * (anos + 0.12)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro IPCA com mínimo de 10% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.20) * (anos + 0.12)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro IPCA com máximo de 20% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif coragem >= 4 and coragem <= 7:
            print(f"Aconselhamos a investir em Fundos Imboliários. Com o investimento de 10 a 20% da sua renda.\nValor mínimo a investir: R${renda * 0.10}\nValor máximo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_fii = ((renda * 0.10) * (anos + 0.15)**anos)
                print(f"\nInvestindo em {anos} ano(s) em FII com mínimo de 10% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
            for futuro in range(1):
                futuro_fii = ((renda * 0.20) * (anos + 0.15)**anos)
                print(f"\nInvestindo em {anos} ano(s) em FII com máximo de 20% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif coragem > 7:
            print(f"Aconselhamos a investir em Ações de Tecnologia. Com o investimento de 10 a 20% da sua renda.\nValor mínimo a investir: R${renda * 0.10}\nValor máximo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_tech = ((renda * 0.10) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com mínimo de 10% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
            for futuro in range(1):
                futuro_tech = ((renda * 0.20) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com máximo de 20% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
    else:
        "Confortável"
        if coragem > 4:
            print(f"Aconselhamos a investir em Tesouro Direto. Com o investimento de mínimo de 20% da sua renda.\nValor mínimo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_selic = ((renda * 0.20) * (anos + 0.13)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro Selic com mínimo de 20% da sua renda. Terá um total máximo de R${futuro_selic:.2f}")
            for futuro in range(1):
                futuro_ipca = ((renda * 0.20) * (anos + 0.12)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Tesouro IPCA com mínimo de 20% da sua renda. Terá um total máximo de R${futuro_ipca:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif coragem >= 4 and coragem <=7:
            print(f"Aconselhamos a investir em Fundos Imobiliários. Com o investimento de mínimo de 20% da sua renda.\nValor mínimo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_fii = ((renda * 0.20) * (anos + 0.15)**anos)
                print(f"\nInvestindo em {anos} ano(s) em FII com mínimo de 20% da sua renda. Terá um total máximo de R${futuro_fii:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop == 1 or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.
        elif coragem > 7:
            print(f"Aconselhamos a investir em Ações de Tecnologia. Com o investimento de mínimo de 20% da sua renda.\nValor mínimo a investir: R${renda * 0.20}\n")
            anos = int(input(f"{user}, por quantos anos prentede investir? "))
            for futuro in range(1):
                futuro_tech = ((renda * 0.20) * (anos + 0.25)**anos)
                print(f"\nInvestindo em {anos} ano(s) em Ações Tech com mínimo de 20% da sua renda. Terá um total máximo de R${futuro_tech:.2f}")
                stop = int(input(f"\n(1) Deseja dar o próximo passo.\n(2) Sair.\n(3) Menu.\n"))
            if stop ==1  or stop == 2:
                break #Apenas para terminar o programa mas pode ser uma etapa que pode ser continuada ou redirecionada para alguma página.