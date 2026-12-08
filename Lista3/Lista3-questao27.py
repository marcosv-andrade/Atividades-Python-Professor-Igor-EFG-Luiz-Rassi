from array import array

notas = array('f', [])

for i in range(1, 5):
    nota = float(input(f"Digite a nota do {i}º bimestre: "))
    notas.append(nota)

soma = 0
for nota in notas:
    soma = soma + nota

media = soma / len(notas)

print(f"Média: {media:.2f}")

if media >= 7.0:
    print("Aprovado")
elif media >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")
