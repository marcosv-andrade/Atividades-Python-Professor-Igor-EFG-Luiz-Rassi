# 25. Vetor de Fases e Estados: lista de fases e lista de True/False, mostrar concluida ou bloqueada
fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]
concluidas = [True, True, False, False]
for i in range(len(fases)):
    if concluidas[i]:
        print(fases[i], "- Concluída")
    else:
        print(fases[i], "- Bloqueada")
# Comentario: floresta true, caverna true, castelo false, vulcao false
