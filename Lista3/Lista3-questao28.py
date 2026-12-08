fila = []

while True:
    print("1 - Adicionar pessoa")
    print("2 - Chamar próximo")
    print("3 - Mostrar fila")
    print("4 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        nome = input("Digite o nome da pessoa: ")
        fila.append(nome)
    elif opcao == 2:
        if len(fila) > 0:
            pessoa = fila.pop(0)
            print(pessoa, "foi chamado(a).")
        else:
            print("A fila está vazia!")
    elif opcao == 3:
        print("Fila:", fila)
    elif opcao == 4:
        print("Encerrando o atendimento.")
        break
