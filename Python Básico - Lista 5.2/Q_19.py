# 19. Efeito de Partícula: Em um motor de jogo, queremos criar 100 partículas de fogo.
# Escreva a estrutura de um loop que repetiria a função criar_particula() 100
# vezes.
particula = 0
for i in range(100):
    particula = particula + 1
    print(f"A particula n{particula} for criada")
