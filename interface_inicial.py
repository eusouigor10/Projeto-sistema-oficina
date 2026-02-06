from tkinter import *

root = Tk()
root.title("Tela inicial")

botao_ir_cadastrar = Button(root, text="CADASTRAR CLIENTE", padx=50, pady=20)
botao_ir_visualizar = Button(root, text="VISUALIZAR CLIENTES",padx=50, pady=20)

botao_ir_cadastrar.pack()
botao_ir_visualizar.pack()

root.mainloop()