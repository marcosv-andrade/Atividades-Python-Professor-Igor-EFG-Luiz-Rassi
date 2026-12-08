energia = 100

while energia > 0:
    acao = input("O herói vai correr ou pular? ")

    if acao == "correr":
        energia = energia - 20
    elif acao == "pular":
        energia = energia - 15

    print("Energia:", energia)

print("O herói desmaiou de cansaço!")
