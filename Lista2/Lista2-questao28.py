saldo = 100
meses = int(input("Por quantos meses você vai deixar o dinheiro no banco? "))

for mes in range(1, meses + 1):
    saldo = saldo * 1.10
    print(f"Mês {mes}: R$ {saldo:.2f}")
