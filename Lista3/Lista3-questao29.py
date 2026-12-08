from array import array

equipes = ("Titãs", "Fênix", "Dragões")
pontos = array('i', [0, 0, 0])

for rodada in range(1, 3):
    print(f"Rodada {rodada}:")
    for i in range(3):
        valor = int(input(f"Pontuação da equipe {equipes[i]}: "))
        pontos[i] = pontos[i] + valor

print("Placar oficial:")
for i in range(3):
    print(f"{equipes[i]}: {pontos[i]} pontos")
