# 17. Sistema de Ataques: Um herói ataca um monstro 5 vezes. A cada ataque, o
# monstro perde 10 de vida. Se a vida_monstro começa em 50, use um loop para
# mostrar a vida diminuindo a cada golpe.
ataque = 10
vida = 50

for i in range(5):
   
    vida = vida - ataque

    print(f"vida do monstro é {vida}")

