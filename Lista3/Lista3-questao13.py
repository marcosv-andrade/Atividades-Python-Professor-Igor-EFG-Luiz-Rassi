# 13. Porteiro do Corujao: lista com 5 convidados, usar in pra liberar ou barrar e len pra mostrar o total
convidados = ["Leon", "Jill", "Claire", "Chris", "Ada"]
nome = input("Digite seu nome: ")
if nome in convidados:
    print("Entrada liberada! Bem-vindo(a),", nome)
else:
    print("Entrada barrada! Você não está na lista.")
print("Total de convidados:", len(convidados))
# Comentario: wesker nao entra, jill entra. total 5
