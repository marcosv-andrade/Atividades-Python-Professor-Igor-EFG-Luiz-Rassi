senha_correta = "dragao123"
tentativas = 0
acertou = False

while tentativas < 3:
    senha = input("Digite a senha: ")
    tentativas = tentativas + 1

    if senha == senha_correta:
        acertou = True
        break
    else:
        print("Senha incorreta, tente novamente!")

if acertou:
    print("Cofre Aberto!")
else:
    print("Cartão Bloqueado! Chamando os guardas!")
