# 2. O Dobrador de Moedas: caixa de moedas, botao Dobrar Tesouro converte com int() e multiplica por 2
import tkinter as tk

def dobrar():
    if campo_moedas.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    moedas = int(campo_moedas.get())
    resultado.config(text=f"Você agora tem {moedas * 2} moedas!")

janela = tk.Tk()
janela.title("O Dobrador de Moedas")

tk.Label(janela, text="Quantas moedas de ouro você tem?").pack()
campo_moedas = tk.Entry(janela)
campo_moedas.pack()

tk.Button(janela, text="Dobrar Tesouro", command=dobrar).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: 50 moedas vira 100
