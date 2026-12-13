# 5. Calculadora de Dias Vividos: Nome e Idade, int(), multiplicar por 365
import tkinter as tk

def calcular():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    nome = campo_nome.get()
    idade = int(campo_idade.get())
    dias = idade * 365
    resultado.config(text=f"{nome}, você já viveu aproximadamente {dias} dias!")

janela = tk.Tk()
janela.title("Calculadora de Dias Vividos")

tk.Label(janela, text="Nome:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Idade em anos:").pack()
campo_idade = tk.Entry(janela)
campo_idade.pack()

tk.Button(janela, text="Calcular", command=calcular).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: 27 anos da 9855 dias
