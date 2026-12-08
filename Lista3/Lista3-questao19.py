servidor = ("192.168.0.1", 8080, "Brasil")

print("Servidor:", servidor)
print("IP:", servidor[0])
print("Porta:", servidor[1])
print("País:", servidor[2])

# servidor[1] = 9090
# Não funciona: a tupla é imutável, não dá para trocar um item depois de criar.
# Para mudar a porta é preciso criar uma tupla nova com os valores atualizados.

servidor_atualizado = ("192.168.0.1", 9090, "Brasil")

print("Servidor atualizado:", servidor_atualizado)
