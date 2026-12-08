n = int(input("Quantos termos da sequência de Fibonacci você quer ver? "))

primeiro = 0
segundo = 1

for i in range(n):
    print(primeiro)
    proximo = primeiro + segundo
    primeiro = segundo
    segundo = proximo
