# 16. Barra de Carregamento: Simule uma barra de carregamento que imprima
# "Carregando... 10%", "Carregando... 20%" até "100%", aumentando de 10 em 10
numero = 0
for i in range (10):
    numero = numero + 10
    print(f"carregando {numero}%")
