# 18. Inventário Infinito: Crie um loop while que permita ao jogador adicionar itens a
# uma lista de inventário até que ele digite "sair".

inventario = []

while True:
    item = input("adicione item ou 'sair")

    if item == "sair":
        break