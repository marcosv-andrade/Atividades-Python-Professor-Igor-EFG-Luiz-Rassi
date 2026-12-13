# 19. Simulador de Cadeado: tupla do servidor, comentar por que nao da pra trocar a porta e criar servidor_atualizado
servidor = ("192.168.0.1", 8080, "Brasil")
print("Servidor:", servidor)
print("IP:", servidor[0])
print("Porta:", servidor[1])
print("País:", servidor[2])
# servidor[1] = 9090
# nao funciona porque tupla nao pode mudar depois de criada
# pra mudar tem que criar outra tupla
servidor_atualizado = ("192.168.0.1", 9090, "Brasil")
print("Servidor atualizado:", servidor_atualizado)
# Comentario: nao podemos atualizar valores numa tupla entao a solucao e criar uma outra
