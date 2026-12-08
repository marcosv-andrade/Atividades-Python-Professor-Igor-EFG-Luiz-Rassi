fichas = 5

while True:
    print("Você tem", fichas, "fichas.")
    print("1 - Jogar Corrida (1 ficha)")
    print("2 - Jogar Luta (2 fichas)")
    print("3 - Comprar mais fichas")
    print("4 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        if fichas >= 1:
            fichas = fichas - 1
            for fase in range(1, 4):
                print("Jogando... Fase", fase, "...")
        else:
            print("Você não tem fichas suficientes!")
    elif opcao == 2:
        if fichas >= 2:
            fichas = fichas - 2
            for fase in range(1, 4):
                print("Jogando... Fase", fase, "...")
        else:
            print("Você não tem fichas suficientes!")
    elif opcao == 3:
        quantidade = int(input("Quantas fichas você quer comprar? "))
        fichas = fichas + quantidade
    elif opcao == 4:
        print("Obrigado por jogar!")
        break

    if fichas == 0:
        print("Suas fichas acabaram!")
        comprar = input("Você quer comprar mais fichas? (s/n) ")
        if comprar == "s":
            quantidade = int(input("Quantas fichas você quer comprar? "))
            fichas = fichas + quantidade
        else:
            print("Fim de jogo!")
            break
