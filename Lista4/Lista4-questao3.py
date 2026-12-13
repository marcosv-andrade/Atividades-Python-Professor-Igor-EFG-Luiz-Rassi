# 3. Calculadora de Troco da Cantina: Dinheiro entregue e Preco do lanche, float(), subtracao e troco com :.2f
import tkinter as tk

def calcular_troco():
    if campo_dinheiro.get() == "" or campo_preco.get() == "":
        resultado.config(text="Preencha todos os campos!")
        return
    dinheiro = float(campo_dinheiro.get())
    preco = float(campo_preco.get())
    troco = dinheiro - preco
    resultado.config(text=f"Troco: R$ {troco:.2f}")

janela = tk.Tk()
janela.title("Calculadora de Troco da Cantina")

tk.Label(janela, text="Dinheiro entregue:").pack()
campo_dinheiro = tk.Entry(janela)
campo_dinheiro.pack()

tk.Label(janela, text="Preço do lanche:").pack()
campo_preco = tk.Entry(janela)
campo_preco.pack()

tk.Button(janela, text="Calcular Troco", command=calcular_troco).pack()

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
#Comentario: 20 menos 7.50 da 12.50 de troco
