# 14. Carrinho de Compras Dinamico: while True pedindo produto ate digitar fim, depois listar com for
carrinho = []
while True:
    produto = input("Digite o nome do produto (ou 'fim' para encerrar): ")
    if produto == "fim":
        break
    carrinho.append(produto)
print("Itens comprados:")
for produto in carrinho:
    print(produto)
# Comentario: vai digitando e colocando no carrinho ate escrever fim
