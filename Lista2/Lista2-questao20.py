total = 0

while True:
    preco = float(input("Digite o preço do produto (0 para encerrar): "))
    if preco == 0:
        break
    total = total + preco

print("Total da compra: R$", total)
