# 26. Radar de Velocidade: constante limite 80 e array de registros, classificar com if/elif/else
from array import array
LIMITE_VELOCIDADE = 80
registros = array('i', [65, 80, 95, 110, 72])
for velocidade in registros:
    if velocidade <= LIMITE_VELOCIDADE:
        print(velocidade, "km/h - Dentro do limite")
    elif velocidade <= 100:
        print(velocidade, "km/h - Multa leve")
    else:
        print(velocidade, "km/h - Multa grave")
# Comentario: 80 dentro do limite, 95 multa leve pq é menor ou igual que 100
