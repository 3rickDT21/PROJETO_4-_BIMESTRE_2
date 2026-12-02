import ctypes
from tkinter import *
from tkinter import ttk

# 1. Ativa o reconhecimento de escala/DPI no Windows para não cortar nem embaçar
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass


def exercicio_1():
    from erick.ex1 import iniciar_gui_ex1
    iniciar_gui_ex1(root)


def exercicio_2():
    from erick.ex2 import iniciar_gui_ex2
    iniciar_gui_ex2(root)


def exercicio_3():
    from erick.ex3 import iniciar_gui_ex3
    iniciar_gui_ex3(root)


def exercicio_4():
    from erick.ex4 import iniciar_gui_ex4
    iniciar_gui_ex4(root)


def exercicio_5():
    from erick.ex5 import iniciar_gui_ex5
    iniciar_gui_ex5(root)


def gui():
    global root

    root = Tk()
    root.attributes('-fullscreen', True)
    root.configure(bg="#1E1E2E")
    root.bind("<Escape>", lambda e: root.destroy())  # Atalho ESC para sair rápido

    # Configuração de estilos
    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Fundo.TFrame", background="#1E1E2E")

    style.configure(
        "Titulo.TLabel",
        background="#1E1E2E",
        foreground="#89B4FA",
        font=("Segoe UI", 32, "bold")
    )

    style.configure(
        "Subtitulo.TLabel",
        background="#1E1E2E",
        foreground="#A6ADC8",
        font=("Segoe UI", 14)
    )

    style.configure(
        "Creditos.TLabel",
        background="#1E1E2E",
        foreground="#6C7086",
        font=("Segoe UI", 11, "italic")
    )

    style.configure(
        "Menu.TButton",
        font=("Segoe UI", 12, "bold"),
        foreground="#1E1E2E",
        background="#89B4FA",
        padding=(20, 18),
        borderwidth=0
    )
    style.map("Menu.TButton", background=[("active", "#B4BEFE")])

    style.configure(
        "Sair.TButton",
        font=("Segoe UI", 11, "bold"),
        foreground="#1E1E2E",
        background="#F38BA8",
        padding=(18, 12),
        borderwidth=0
    )
    style.map("Sair.TButton", background=[("active", "#EBA0AC")])

    # Frame principal centralizado
    frm = ttk.Frame(root, padding=30, style="Fundo.TFrame")
    frm.place(relx=0.5, rely=0.5, anchor="center")

    # Faz as 3 colunas terem exatamente o mesmo tamanho
    for col in range(3):
        frm.columnconfigure(col, weight=1, uniform="grupo_botoes")

    # Título
    ttk.Label(
        frm,
        text="🧪 APRENDENDO QUÍMICA",
        style="Titulo.TLabel"
    ).grid(column=0, row=0, columnspan=3, pady=(0, 10))

    # Subtítulo
    ttk.Label(
        frm,
        text="Selecione uma ferramenta abaixo para começar:",
        style="Subtitulo.TLabel"
    ).grid(column=0, row=1, columnspan=3, pady=(0, 35))

    # 2. Botões organizados em 2 linhas (3 em cima, 2 embaixo) com sticky="ew"
    botoes = [
        ("BASES NITROGENADAS", exercicio_1, 2, 0),
        ("BASES NITROGENADAS - RNA", exercicio_2, 2, 1),
        ("BASES NITROGENADAS - Calcular", exercicio_3, 2, 2),
        ("Calculadora de Massa Molar", exercicio_4, 3, 0),
        ("Diagrama de Pauling", exercicio_5, 3, 1),
    ]

    for texto, comando, linha, coluna in botoes:
        ttk.Button(
            frm,
            text=texto,
            style="Menu.TButton",
            command=comando
        ).grid(column=coluna, row=linha, padx=12, pady=12, sticky="ew")

    # Botão sair
    ttk.Button(
        frm,
        text="SAIR DA APLICAÇÃO",
        style="Sair.TButton",
        command=root.destroy
    ).grid(column=0, row=4, columnspan=3, pady=(40, 20))

    # Créditos
    ttk.Label(
        frm,
        text="Desenvolvido por: Ana Laura • Erick • Gabriela • Kaike • Murilo",
        style="Creditos.TLabel"
    ).grid(column=0, row=5, columnspan=3)

    root.mainloop()


if __name__ == "__main__":
    gui()
