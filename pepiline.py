def validar_valor(valor):
    if valor <= 0 or valor > 10000:
        return False
    return True

def analisar_dados(lista):
    if len(lista) == 0:
        return (0,0)
    fatu_total = sum(vendas)
    media_total = fatu_total / len(lista)
    return (fatu_total, media_total)

vendas = []
nome = input("Informe o nome da filial: ")

while True:
    valor = float(input("Valor da venda: "))

    if validar_valor(valor):
        vendas.append(valor)
        print("Venda adicionada!")
    else:
        print("Valor inválido! Digite entre 0 e 10.000.")
        continue

    parar = input("Deseja adicionar outra venda? (s/n): ")
    if parar.lower() == "n":
        break
#print("Lista final:", vendas) - teste 

resultado = analisar_dados(vendas)
media = resultado[1]
faturamento = resultado[0]

if media > 5000:

    print(f"\n  RELATÓRIO DE SAÍDA ")
    print("----------------------")
    print(f"\nFilial: {nome}")
    print("Status: Alta Performance")
    print(f"Faturamento total:", resultado[0])
    print(f"Média das vendas:", resultado[1])

    print(f"\nLista de vendas:")

    contador = 1
    for valor in vendas:
        print(f"{contador}ª venda: R$ {valor:.2f}")
        contador += 1
elif media > 2000 and media <= 5000:

    print(f"\n  RELATÓRIO DE SAÍDA ")
    print("----------------------")
    print(f"\nFilial: {nome}")
    print("Status: Performance Estável")
    print(f"Faturamento total:", resultado[0])
    print(f"Média das vendas:", resultado[1])

    print(f"\nLista de vendas:")

    contador = 1
    for valor in vendas:
        print(f"{contador}ª venda: R$ {valor:.2f}")
        contador += 1
else:
    print(f"\n  RELATÓRIO DE SAÍDA ")
    print("----------------------")
    print(f"\nFilial: {nome}")
    print("Status: Performance Estável")
    print(f"Faturamento total:", resultado[0])
    print(f"Média das vendas:", resultado[1])

    print(f"\nLista de vendas:")

    contador = 1
    for valor in vendas:
        print(f"{contador}ª venda: R$ {valor:.2f}")
        contador += 1