fila = ["Ana", "Pedro", "João"]

novo_aluno = input("Qual o nome do novo aluno? ")
fila.append(novo_aluno)

print("Fila agora:", fila)

atendido = fila.pop(0)
print(atendido, "saiu para lanchar.")
print("Fila agora:", fila)
