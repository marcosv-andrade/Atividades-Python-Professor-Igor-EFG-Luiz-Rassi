from array import array

placares = array('i', [150, 320, 480, 900])

nova_pontuacao = int(input("Digite sua pontuação: "))
placares.append(nova_pontuacao)

print("Pontuações registradas:")
for pontuacao in placares:
    print(pontuacao)
