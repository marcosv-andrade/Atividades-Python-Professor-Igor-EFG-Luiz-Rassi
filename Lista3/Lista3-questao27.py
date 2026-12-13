# 27. Boletim Escolar Automatizado: array vazio, pedir 4 notas, somar, media e situacao
from array import array
notas = array('f', [])
for i in range(1, 5):
    nota = float(input("Digite a nota do " + str(i) + "º bimestre: "))
    notas.append(nota)
soma = 0
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
print("Média:", round(media, 2))
if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")
# Comentario: soma tudo divide por 4, 7.5 aprovado
