# 20. Placar do Fliperama: array i com pontuacoes, pedir uma nova e adicionar com append
from array import array
placares = array('i', [150, 320, 480, 900])
pontos = int(input("Digite sua pontuação: "))
placares.append(pontos)
print("Pontuações registradas:")
for p in placares:
    print(p)
# Comentario: se colocar decimal da type error
