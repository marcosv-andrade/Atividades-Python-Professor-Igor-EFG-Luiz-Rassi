# 21. Cardapio da Cantina com Centavos: array f de precos, pedir codigo e dinheiro, calcular troco ou falta
from array import array
precos = array('f', [5.50, 3.25, 12.00, 7.80])
codigo = int(input("Digite o código do lanche (0 a 3): "))
dinheiro = float(input("Quanto dinheiro você tem? "))
preco = precos[codigo]
if dinheiro >= preco:
    troco = dinheiro - preco
    print("Troco: R$", round(troco, 2))
else:
    falta = preco - dinheiro
    print("Falta R$", round(falta, 2))
# Comentario: codigo 2 é 12 reais, com 10 falta 2
