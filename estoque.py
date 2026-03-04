#DESAFIO
vendas_brutas = [(101, "Monitor", 5, 1200.0), (102, "Mouse", 50, 80.0), (103,"Teclado", 8, 150.0), (104, "Case", 3, 50.0)]
total = 0
valor_atual = []
for i in vendas_brutas:
    id = i[0]
    item = i[1]
    quant = i[2]
    valor_uni = i[3]

    valor_inv = quant * valor_uni
    total += valor_inv  
    if quant <10:
        print(f"{item} está em estoque baixo.")
    print(f"O valor total do {item} é de R${valor_inv}")
    print(f"O valor total do estoque é de R${total}")

    reajuste = valor_uni * 2  

    valor_atual.append((id, item, quant, reajuste))

print(valor_atual)