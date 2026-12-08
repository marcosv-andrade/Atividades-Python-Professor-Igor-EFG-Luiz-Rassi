andar_atual = 0

while True:
    destino = int(input("Para qual andar você quer ir? (ou -1 para sair) "))

    if destino == -1:
        break

    if destino > andar_atual:
        for andar in range(andar_atual + 1, destino + 1):
            print("Andar", andar)
    else:
        for andar in range(andar_atual - 1, destino - 1, -1):
            print("Andar", andar)

    andar_atual = destino

print("Elevador desligado.")
