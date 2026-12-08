from array import array

volta1 = float(input("Digite o tempo da volta 1 (em segundos): "))
volta2 = float(input("Digite o tempo da volta 2 (em segundos): "))
volta3 = float(input("Digite o tempo da volta 3 (em segundos): "))

tempos = array('f', [volta1, volta2, volta3])

for tempo in tempos:
    print(f"{tempo:.2f} segundos")
