# 6. Contador de XP: sem caixa de digitacao, placar Pontos de XP: 0, botoes + e -, pontos fora das funcoes com global
import tkinter as tk

pontos = 0

def somar():
    global pontos
    pontos = pontos + 1
    placar.config(text=f"Pontos de XP: {pontos}")

def diminuir():
    global pontos
    pontos = pontos - 1
    placar.config(text=f"Pontos de XP: {pontos}")

janela = tk.Tk()
janela.title("Contador de XP")

placar = tk.Label(janela, text="Pontos de XP: 0")
placar.pack()

tk.Button(janela, text="+", command=somar).pack()
tk.Button(janela, text="-", command=diminuir).pack()

janela.mainloop()
#Comentario: clica + tres vezes e - uma, fica 2
