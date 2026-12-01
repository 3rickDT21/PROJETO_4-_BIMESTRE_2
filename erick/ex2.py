
import tkinter as tk
from tkinter import ttk, messagebox


def iniciar_gui_ex2(parent=None):

    janela = tk.Toplevel(parent)
    janela.title("Bases Nitrogenadas - RNA")

    # DIMENSÕES DA JANELA
    LARGURA = 850
    ALTURA = 600

    # CENTRALIZAR A JANELA NA TELA
    janela.update_idletasks()

    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()

    pos_x = (largura_tela - LARGURA) // 2
    pos_y = (altura_tela - ALTURA) // 2

    janela.geometry(
        f"{LARGURA}x{ALTURA}+{pos_x}+{pos_y}"
    )

    janela.configure(bg="#1E1E2E")
    janela.resizable(False, False)

    # CORES
    FUNDO = "#1E1E2E"
    PAINEL = "#313244"
    AZUL = "#89B4FA"
    TEXTO = "#CDD6F4"
    VERDE = "#A6E3A1"
    VERMELHO = "#F38BA8"

    # ESTILOS
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Acao.TButton",
        background=AZUL,
        foreground=FUNDO,
        font=("Segoe UI", 12, "bold"),
        padding=12,
        borderwidth=0
    )

    style.map(
        "Acao.TButton",
        background=[("active", "#B4BEFE")]
    )

    # TÍTULO
    tk.Label(
        janela,
        text="🧬 BASES NITROGENADAS - RNA",
        font=("Segoe UI", 27, "bold"),
        bg=FUNDO,
        fg=AZUL
    ).pack(pady=(30, 5))

    tk.Label(
        janela,
        text="Conversor de sequências complementares de RNA",
        font=("Segoe UI", 12),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 30))

    # PAINEL PRINCIPAL
    painel = tk.Frame(
        janela,
        bg=PAINEL,
        padx=35,
        pady=25
    )

    painel.pack(fill="x", padx=60)

    tk.Label(
        painel,
        text="DIGITE UMA SEQUÊNCIA DE BASES NITROGENADAS \n PARA RETORNAR UMA SEQUÊNCIA RNA:",
        font=("Segoe UI", 12, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w")

    # CAMPO DE ENTRADA
    entrada = tk.Entry(
        painel,
        font=("Consolas", 20, "bold"),
        bg="#45475A",
        fg="white",
        insertbackground="white",
        justify="center",
        relief="flat"
    )

    entrada.pack(fill="x", pady=20, ipady=12)

    tk.Label(
        painel,
        text="A = U     |     T = A     |     C = G     |     G = C",
        font=("Consolas", 12, "bold"),
        bg=PAINEL,
        fg=AZUL
    ).pack(pady=5)

    # PAINEL DE RESULTADO
    resultado_frame = tk.Frame(
        janela,
        bg=PAINEL,
        padx=30,
        pady=25
    )

    resultado_frame.pack(
        fill="x",
        padx=60,
        pady=25
    )

    tk.Label(
        resultado_frame,
        text="SEQUÊNCIA COMPLEMENTAR",
        font=("Segoe UI", 13, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack()

    resultado = tk.Label(
        resultado_frame,
        text="Aguardando sequência...",
        font=("Consolas", 25, "bold"),
        bg=PAINEL,
        fg=VERDE,
        wraplength=650
    )

    resultado.pack(pady=20)

    # INFORMAÇÃO
    status = tk.Label(
        janela,
        text="Aguardando entrada de dados",
        font=("Segoe UI", 10),
        bg=FUNDO,
        fg="#A6ADC8"
    )

    status.pack(pady=5)

    # FUNÇÃO DE CONVERSÃO
    def converter():

        resp = entrada.get().upper().strip()

        if resp == "":
            messagebox.showwarning(
                "Atenção",
                "Digite uma sequência de bases nitrogenadas!",
                parent=janela
            )
            entrada.focus_set()
            return

        codigo = ""

        for letra in resp:

            if letra == "A":
                codigo += "U"

            elif letra == "T":
                codigo += "A"

            elif letra == "C":
                codigo += "G"

            elif letra == "G":
                codigo += "C"

            else:
                messagebox.showerror(
                    "Sequência inválida",
                    f"O caractere '{letra}' não é uma base nitrogenada válida!\n\n"
                    "Utilize apenas A, T, C e G.",
                    parent=janela
                )

                resultado.config(
                    text="Sequência inválida",
                    fg=VERMELHO
                )

                status.config(
                    text="Erro na sequência informada",
                    fg=VERMELHO
                )

                entrada.focus_set()
                return

        # EXIBIR RESULTADO
        resultado.config(
            text=codigo,
            fg=VERDE
        )

        status.config(
            text=f"Conversão realizada com sucesso! | {len(resp)} bases encontradas",
            fg=VERDE
        )

    # FUNÇÃO LIMPAR
    def limpar():

        entrada.delete(0, tk.END)

        resultado.config(
            text="Aguardando sequência...",
            fg=VERDE
        )

        status.config(
            text="Aguardando entrada de dados",
            fg="#A6ADC8"
        )

        entrada.focus_set()

    # BOTÕES
    botoes = tk.Frame(
        janela,
        bg=FUNDO
    )

    botoes.pack(pady=10)

    ttk.Button(
        botoes,
        text="CONVERTER SEQUÊNCIA",
        style="Acao.TButton",
        command=converter
    ).pack(side="left", padx=10)

    ttk.Button(
        botoes,
        text="LIMPAR",
        style="Acao.TButton",
        command=limpar
    ).pack(side="left", padx=10)

    # ENTER PARA CONVERTER
    entrada.bind(
        "<Return>",
        lambda event: converter()
    )

    # FOCO INICIAL
    entrada.focus_set()

    return janela


if __name__ == "__main__":

    raiz = tk.Tk()
    raiz.withdraw()

    iniciar_gui_ex2(raiz)

    raiz.mainloop()
