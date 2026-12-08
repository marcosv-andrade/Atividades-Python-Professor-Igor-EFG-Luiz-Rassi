inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]

print("Inventário:", inventario)

indice = int(input("Digite o número do item que você quer usar (0 a 3): "))
item = inventario.pop(indice)

print("Você usou:", item)
print("Inventário agora:", inventario)
