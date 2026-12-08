from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])

codigo = int(input("Digite o código do lanche (0 a 3): "))
dinheiro = float(input("Quanto dinheiro você tem? "))

preco = precos[codigo]

if dinheiro >= preco:
    troco = dinheiro - preco
    print(f"Troco: R$ {troco:.2f}")
else:
    falta = preco - dinheiro
    print(f"Falta R$ {falta:.2f}")
