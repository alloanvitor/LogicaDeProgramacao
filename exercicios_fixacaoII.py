# #Operadores+Condicionais

# peso = float(input("Informe seu peso: "))
# alt = float(input("Informe sua altura: "))

# imc = (peso /(alt**2))

# if imc < 18.5:
#     print("Abaixo do peso.")
# elif imc == 18.5 or imc <= 24.9:
#     print("Peso normal.")
# elif imc == 25.0 or imc <= 29.9:
#     print("Seu estado atual é obesidade.")
# else:
#     print("É necessário ir atrás de um médico, urgente")

# #For+Operadores de Associação:
# quantidade = 0
# aleat = str(input("Escreva seu nome completo ou uma frase qualquer: "))

# vog = "aeiouAEIOU"

# for caractere in aleat:
#     if caractere in vog:
#         quantidade += 1

# print(f"{quantidade} é a quantidade voagis na sua frase")

#Repetição WHILE + Condicionais + Atribuição:

# saldo = 500.0
# while True:
#     menu = int(input(f" (1) Depositar \n (2) Sacar \n (3) Sair \n"))
#     if menu == 1:
#         print(f"Seu saldo atual é de: {saldo}")
#         dep = float(input("Insira o valor de depósito: "))
#         saldo += dep
#         print(f"Seu saldo atual é de: {saldo}")
#     elif menu == 2:
#         print(f"Seu saldo atual é de: {saldo}")
#         sac = float(input("Informe o valor que deseja sacar: "))
#         if saldo < sac:
#             print("Saldo Insuficiente.")
#             menu == 2
#         else: 
#             saldo -= sac
#             print(f"Seu saldo atual é de: {saldo}")
#     elif menu == 3:
#         print(f"Obrigado por utilizar o banco Senai. Até a próxima!")
#         break

#Identidade + Coleções Simples:

# dados_originais = [10,20,30]

# dados_referencia = dados_originais

# dados_copia = [10,20,30]

# print(f"Dados de referência é o mesmo que os dados originais? {dados_referencia is dados_originais}")
# print(f"Dados de referência é o mesmo que os dados originais? {dados_referencia is not dados_originais}")