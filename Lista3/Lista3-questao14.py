carrinho = []

while True:
    produto = input("Digite o nome do produto (ou 'fim' para encerrar): ")

    if produto == "fim":
        break

    carrinho.append(produto)

print("Itens comprados:")
for produto in carrinho:
    print(produto)
