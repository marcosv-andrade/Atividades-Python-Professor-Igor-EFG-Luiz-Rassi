senha_correta = "dragao123"

senha = input("Digite a senha: ")

while senha != senha_correta:
    print("Senha incorreta, tente novamente!")
    senha = input("Digite a senha: ")

print("Cofre Aberto!")
