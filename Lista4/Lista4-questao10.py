# 10. Fila da Cantina Visual: fila = [], Nome do Aluno, append, delete(0, tk.END), mostrar len(fila) e os nomes
import tkinter as tk

fila = []

def entrar_na_fila():
    if campo_nome.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    nome = campo_nome.get()
    fila.append(nome)
    campo_nome.delete(0, tk.END)
    resultado.config(text=f"Total na fila: {len(fila)}\nFila: {fila}")

janela = tk.Tk()
janela.title("Fila da Cantina")

tk.Label(janela, text="Nome do Aluno:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Button(janela, text="Entrar na Fila", command=entrar_na_fila).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: adiciona eles a lista
