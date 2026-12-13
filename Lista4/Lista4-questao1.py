# 1. Cracha Digital do Heroi: duas caixas, Nome do Heroi e Classe, botao Gerar Cracha junta os textos com f-string
import tkinter as tk

def gerar_cracha():
    nome = campo_nome.get()
    classe = campo_classe.get()
    if nome == "" or classe == "":
        resultado.config(text="Preencha todos os campos!")
        return
    resultado.config(text=f"Herói: {nome} | Classe: {classe}")

janela = tk.Tk()
janela.title("Crachá Digital do Herói")

tk.Label(janela, text="Nome do Herói:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Classe:").pack()
campo_classe = tk.Entry(janela)
campo_classe.pack()

tk.Button(janela, text="Gerar Crachá", command=gerar_cracha).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: heroi leon classe guerreiro
