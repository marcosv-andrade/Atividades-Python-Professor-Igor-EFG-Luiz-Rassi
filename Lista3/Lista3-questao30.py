from array import array

OURO_INICIAL = 100
heroi = ("Aventureiro", "Guilda de Bronze")
produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])
mochila = []

ouro = OURO_INICIAL

while True:
    print("Catálogo da taverna:")
    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]}: R$ {precos[i]:.2f}")

    print("Ouro:", ouro)
    escolha = int(input("Qual item você quer comprar? (ou -1 para sair) "))

    if escolha == -1:
        break

    if ouro >= precos[escolha]:
        ouro = ouro - precos[escolha]
        mochila.append(produtos[escolha])
        print(produtos[escolha], "comprado(a)!")
    else:
        print("Ouro insuficiente!")

print("Ficha do herói:")
print("Nome:", heroi[0])
print("Guilda:", heroi[1])
print("Itens comprados:", mochila)
print("Ouro restante:", ouro)
