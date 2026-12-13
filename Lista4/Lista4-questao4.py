# 4. Golpe Critico da Estrela Ninja: Nome do Ataque e Dano Base, int(), multiplicar por 3 com *
import tkinter as tk

def atacar():
    if campo_ataque.get() == "" or campo_dano.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    ataque = campo_ataque.get()
    dano = int(campo_dano.get())
    dano_total = dano * 3
    resultado.config(text=f"O golpe {ataque} causou {dano_total} de dano crítico!")

janela = tk.Tk()
janela.title("Golpe Crítico da Estrela Ninja")

tk.Label(janela, text="Nome do Ataque:").pack()
campo_ataque = tk.Entry(janela)
campo_ataque.pack()

tk.Label(janela, text="Dano Base:").pack()
campo_dano = tk.Entry(janela)
campo_dano.pack()

tk.Button(janela, text="Atacar Chefão", command=atacar).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: dano 20 vezes 3 da 60 de dano critico
