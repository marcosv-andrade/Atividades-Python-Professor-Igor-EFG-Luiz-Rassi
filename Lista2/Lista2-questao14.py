total_ouro = 0

for i in range(1, 6):
    moedas = int(input(f"Quantas moedas você encontrou no baú {i}? "))
    total_ouro = total_ouro + moedas

print("Riqueza total:", total_ouro, "moedas de ouro!")
