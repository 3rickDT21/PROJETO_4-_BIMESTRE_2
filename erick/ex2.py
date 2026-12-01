import tkinter as tk
from tkinter import ttk


def iniciar_gui_ex2(parent=None):

    janela = tk.Toplevel(parent)

    janela.title("Tabela Periódica do Erick")
    janela.geometry("900x600")
    janela.configure(bg="#1e1e1e")

    # Painel lateral
    painel = tk.Frame(
        janela,
        bg="#2d2d2d",
        padx=30,
        pady=20,
        width=260
    )

    painel.pack(side="left", fill="y")

    # Título
    titulo = tk.Label(
        painel,
        text="BASES NITROGENADAS - RNA",
        bg="#2d2d2d",
        fg="white",
        font=("Arial", 16, "bold")
    )

    titulo.pack(pady=20)

    # Botão de teste
    botao = ttk.Button(
        painel,
        text="Teste"
    )

    botao.pack(pady=10)


if __name__ == "__main__":
    iniciar_gui_ex2()