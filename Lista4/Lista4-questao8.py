# 8. Boletim Escolar na Tela: Nota 1 e Nota 2, float(), media (nota1 + nota2) / 2, if/elif/else aprovado recuperacao reprovado
import tkinter as tk

def ver_resultado():
    if campo_nota1.get() == "" or campo_nota2.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    nota1 = float(campo_nota1.get())
    nota2 = float(campo_nota2.get())
    media = (nota1 + nota2) / 2
    if media >= 7.0:
        status = "Aprovado"
    elif media >= 5.0:
        status = "Recuperação"
    else:
        status = "Reprovado"
    resultado.config(text=f"Média: {media:.2f} - {status}")

janela = tk.Tk()
janela.title("Boletim Escolar")

tk.Label(janela, text="Nota 1:").pack()
campo_nota1 = tk.Entry(janela)
campo_nota1.pack()

tk.Label(janela, text="Nota 2:").pack()
campo_nota2 = tk.Entry(janela)
campo_nota2.pack()

tk.Button(janela, text="Ver Resultado", command=ver_resultado).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: nota 8 e 6 media 7 aprovado
