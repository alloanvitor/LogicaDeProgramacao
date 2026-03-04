#CASE

saldo_incial = 1000.0
checkpoint = saldo_incial
saldo_final = checkpoint

print(f"checkpoint é igual ao local de memória? {checkpoint is saldo_incial}")

while True:
    nome = str(input("Informe seu login de usuário auditor: "))
    if "*" in nome or "#" in nome:
        print("Digite novamente seu login.")
    else:
        print("Acesso ao usuário liberado.")
        break

for i in {1}:
    valor = float(input(f"Insira o valor da transação desejada: "))
    if valor > 500.0:
        print("Transação de alto valor!")
    if valor < 0 and (valor * -1) > saldo_final:
        print(f"ERRO ERRO ERRO ERRO \n Não é pssível dar continuidade na transação.")
    else:
        saldo_final = saldo_final + valor

print(f"O saldo final é de: {saldo_final}")
print(f"Saldo final é o mesmo que checkpoint? {saldo_final is checkpoint}")
