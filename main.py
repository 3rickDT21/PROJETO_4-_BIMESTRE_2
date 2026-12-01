
from tkinter import *
from tkinter import ttk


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
    from erick.tabela import iniciar_tabela
    iniciar_tabela(root)

    print("CALCULADORA MASSA MOLAR")


def exercicio_5():
    print("DECODIFICADOR DO DIAGRAMA DE PAULING")


def gui():
    global root

    root = Tk()
    root.attributes('-fullscreen', True)
    root.configure(bg="#1E1E2E")

    # Configuração de estilos
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Fundo.TFrame",
        background="#1E1E2E"
    )

    style.configure(
        "Titulo.TLabel",
        background="#1E1E2E",
        foreground="#89B4FA",
        font=("Segoe UI", 36, "bold")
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

    # Estilo dos botões principais
    style.configure(
        "Menu.TButton",
        font=("Segoe UI", 13, "bold"),
        foreground="#1E1E2E",
        background="#89B4FA",
        padding=(20, 18),
        borderwidth=0
    )

    style.map(
        "Menu.TButton",
        background=[("active", "#B4BEFE")]
    )

    # Estilo do botão sair
    style.configure(
        "Sair.TButton",
        font=("Segoe UI", 11, "bold"),
        foreground="#1E1E2E",
        background="#F38BA8",
        padding=(15, 10),
        borderwidth=0
    )

    style.map(
        "Sair.TButton",
        background=[("active", "#EBA0AC")]
    )

    # Frame principal
    frm = ttk.Frame(
        root,
        padding=40,
        style="Fundo.TFrame"
    )

    frm.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    # Título
    ttk.Label(
        frm,
        text="🧪 APRENDENDO QUÍMICA",
        style="Titulo.TLabel"
    ).grid(
        column=0,
        row=0,
        columnspan=5,
        pady=(0, 10)
    )

    # Subtítulo
    ttk.Label(
        frm,
        text="Selecione uma ferramenta abaixo para começar:",
        style="Subtitulo.TLabel"
    ).grid(
        column=0,
        row=1,
        columnspan=5,
        pady=(0, 40)
    )

    # Botões dos exercícios
    ttk.Button(
        frm,
        text="BASES NITROGENADAS",
        width=26,
        style="Menu.TButton",
        command=exercicio_1
    ).grid(
        column=0,
        row=2,
        padx=10,
        pady=10
    )

    ttk.Button(
        frm,
        text="BASES NITROGENADAS - RNA",
        width=26,
        style="Menu.TButton",
        command=exercicio_2
    ).grid(
        column=1,
        row=2,
        padx=10,
        pady=10
    )

    ttk.Button(
        frm,
        text="BASES NITROGENADAS - Calcular",
        width=26,
        style="Menu.TButton",
        command=exercicio_3
    ).grid(
        column=2,
        row=2,
        padx=10,
        pady=10
    )

    ttk.Button(
        frm,
        text="Calculadora de Massa Molar",
        width=26,
        style="Menu.TButton",
        command=exercicio_4
    ).grid(
        column=3,
        row=2,
        padx=10,
        pady=10
    )

    ttk.Button(
        frm,
        text="Diagrama de Pauling",
        width=26,
        style="Menu.TButton",
        command=exercicio_5
    ).grid(
        column=4,
        row=2,
        padx=10,
        pady=10
    )

    # Botão sair
    ttk.Button(
        frm,
        text="SAIR DA APLICAÇÃO",
        style="Sair.TButton",
        command=root.destroy
    ).grid(
        column=0,
        row=3,
        columnspan=5,
        pady=(50, 20)
    )

    # Créditos
    ttk.Label(
        frm,
        text="Desenvolvido por: Ana Laura • Erick • Gabriela • Kaique • Murilo",
        style="Creditos.TLabel"
    ).grid(
        column=0,
        row=4,
        columnspan=5
    )

    root.mainloop()


if __name__ == "__main__":
    gui()
