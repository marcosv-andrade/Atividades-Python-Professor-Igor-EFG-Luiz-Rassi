convidados = ["Ana", "Pedro", "João", "Maria", "Lucas"]

nome = input("Digite seu nome: ")

if nome in convidados:
    print("Entrada liberada! Bem-vindo(a),", nome)
else:
    print("Entrada barrada! Você não está na lista.")

print("Total de convidados:", len(convidados))
