# 11. A Fila da Cantina Interativa: fila com Ana, Pedro e Joao, colocar aluno novo no final com append e atender o primeiro com pop(0)
fila = ["Ana", "Pedro", "João"]
nome = input("Qual o nome do novo aluno? ")
fila.append(nome)
print("Fila agora:", fila)
atendido = fila.pop(0)
print(atendido, "saiu para lanchar.")
print("Fila agora:", fila)
# Comentario: ana sai e pedro vira o 0
