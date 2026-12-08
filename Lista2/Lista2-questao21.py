vida_heroi = 100
vida_goblin = 80

while vida_heroi > 0 and vida_goblin > 0:
    print("Vida do Herói:", vida_heroi)
    print("Vida do Goblin:", vida_goblin)
    escolha = int(input("Escolha: 1-Atacar ou 2-Curar? "))

    if escolha == 1:
        vida_goblin = vida_goblin - 15
    elif escolha == 2:
        vida_heroi = vida_heroi + 10

    if vida_goblin > 0:
        vida_heroi = vida_heroi - 12

if vida_heroi > 0:
    print("O Herói venceu!")
else:
    print("O Goblin venceu!")
