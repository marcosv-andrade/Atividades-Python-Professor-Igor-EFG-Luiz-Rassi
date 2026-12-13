# 22. Unindo Baus na Cartela: pedir dano de 3 golpes, guardar em array i e somar com for
from array import array
golpe1 = int(input("Digite o dano do primeiro ataque: "))
golpe2 = int(input("Digite o dano do segundo ataque: "))
golpe3 = int(input("Digite o dano do terceiro ataque: "))
danos = array('i', [golpe1, golpe2, golpe3])
total = 0
for dano in danos:
    total = total + dano
print("Dano total do combo:", total)
# Comentario: 10+20+30=60
