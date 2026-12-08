from array import array

golpe1 = int(input("Digite o dano do primeiro ataque: "))
golpe2 = int(input("Digite o dano do segundo ataque: "))
golpe3 = int(input("Digite o dano do terceiro ataque: "))

danos = array('i', [golpe1, golpe2, golpe3])

dano_total = 0
for dano in danos:
    dano_total = dano_total + dano

print("Dano total do combo:", dano_total)
