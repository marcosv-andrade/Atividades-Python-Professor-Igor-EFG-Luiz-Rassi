# 15. Consumo de Itens na Batalha: mostrar inventario, pedir o numero do item e remover com pop
inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]
print("Inventário:", inventario)
numero = int(input("Digite o número do item que você quer usar (0 a 3): "))
item = inventario.pop(numero)
print("Você usou:", item)
print("Inventário agora:", inventario)
# Comentario: digitei 2 saiu a bomba de fumaca
