# 24. Painel de Controles Arcade: array u com teclas e lista de direcoes, imprimir a relacao
from array import array
teclas = array('u', ['W', 'A', 'S', 'D'])
direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]
for i in range(4):
    print("Tecla", teclas[i], "-> Mover para", direcoes[i])
# Comentario: tecla é uma letra so, direcao é texto
