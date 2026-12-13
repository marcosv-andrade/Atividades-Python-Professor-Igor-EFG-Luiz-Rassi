# 7. Catraca da Guilda de Robotica: Nome e Idade, int(), if idade >= 14 libera com fg green, senao fg red
import tkinter as tk

def verificar():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text="Preencha todos os campos!", fg="black")
        return
    nome = campo_nome.get()
    idade = int(campo_idade.get())
    if idade >= 14:
        resultado.config(text=f"Acesso liberado, {nome}!", fg="green")
    else:
        resultado.config(text=f"Acesso negado, {nome}! Idade mínima: 14 anos.", fg="red")

janela = tk.Tk()
janela.title("Catraca da Guilda de Robótica")

tk.Label(janela, text="Nome:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Idade:").pack()
campo_idade = tk.Entry(janela)
campo_idade.pack()

tk.Button(janela, text="Verificar Acesso", command=verificar).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: 14 libera, cor verde
