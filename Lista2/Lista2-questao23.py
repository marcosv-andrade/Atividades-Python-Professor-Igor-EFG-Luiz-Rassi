numero_secreto = 42
tentativas = 0

while True:
    palpite = int(input("Adivinhe o número secreto: "))
    tentativas = tentativas + 1

    if palpite == numero_secreto:
        print("Você acertou em", tentativas, "tentativas!")
        break
    elif palpite > numero_secreto:
        print("Chutou alto! Tente um menor.")
    else:
        print("Chutou baixo! Tente um maior.")
