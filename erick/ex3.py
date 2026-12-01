
import tkinter as tk
from tkinter import ttk, messagebox


def iniciar_gui_ex3(parent=None):

    janela = tk.Toplevel(parent) if parent else tk.Tk()

    janela.title("Contador de Bases Nitrogenadas")

    # DIMENSÕES DA JANELA
    LARGURA = 850
    ALTURA = 750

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
        text="🧬 CONTADOR DE BASES NITROGENADAS",
        font=("Segoe UI", 23, "bold"),
        bg=FUNDO,
        fg=AZUL
    ).pack(pady=(25, 5))

    tk.Label(
        janela,
        text="Contagem e porcentagem das bases nitrogenadas",
        font=("Segoe UI", 12),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 20))

    # PAINEL DE ENTRADA
    painel = tk.Frame(
        janela,
        bg=PAINEL,
        padx=35,
        pady=20
    )

    painel.pack(fill="x", padx=60)

    tk.Label(
        painel,
        text="DIGITE UMA SEQUÊNCIA DE BASES NITROGENADAS:",
        font=("Segoe UI", 12, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w")

    entrada = tk.Entry(
        painel,
        font=("Consolas", 20, "bold"),
        bg="#45475A",
        fg="white",
        insertbackground="white",
        justify="center",
        relief="flat"
    )

    entrada.pack(fill="x", pady=15, ipady=10)

    tk.Label(
        painel,
        text="A = ADENINA    |    T = TIMINA    |    C = CITOSINA    |    G = GUANINA",
        font=("Consolas", 10, "bold"),
        bg=PAINEL,
        fg=AZUL
    ).pack(pady=5)

    tk.Label(
        painel,
        text="LIMITE MÁXIMO: 10 BASES",
        font=("Segoe UI", 10, "bold"),
        bg=PAINEL,
        fg=VERMELHO
    ).pack(pady=5)

    # PAINEL DE RESULTADOS
    resultado_frame = tk.Frame(
        janela,
        bg=PAINEL,
        padx=25,
        pady=15
    )

    resultado_frame.pack(
        fill="x",
        padx=60,
        pady=20
    )

    tk.Label(
        resultado_frame,
        text="RESULTADO DA CONTAGEM",
        font=("Segoe UI", 14, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack(pady=(0, 15))

    # CABEÇALHO DA TABELA
    tabela = tk.Frame(
        resultado_frame,
        bg=PAINEL
    )

    tabela.pack(fill="x")

    tk.Label(
        tabela,
        text="BASE",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=AZUL,
        width=12
    ).grid(row=0, column=0, pady=8)

    tk.Label(
        tabela,
        text="QUANTIDADE",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=AZUL,
        width=15
    ).grid(row=0, column=1, pady=8)

    tk.Label(
        tabela,
        text="PORCENTAGEM",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=AZUL,
        width=15
    ).grid(row=0, column=2, pady=8)

    # LINHAS DE RESULTADO
    linhas = {}

    for i, base in enumerate(["A", "T", "C", "G"], start=1):

        tk.Label(
            tabela,
            text=base,
            font=("Consolas", 17, "bold"),
            bg=PAINEL,
            fg=VERDE,
            width=12
        ).grid(row=i, column=0, pady=8)

        quantidade = tk.Label(
            tabela,
            text="0",
            font=("Consolas", 16, "bold"),
            bg=PAINEL,
            fg=TEXTO,
            width=15
        )

        quantidade.grid(row=i, column=1, pady=8)

        porcentagem = tk.Label(
            tabela,
            text="0%",
            font=("Consolas", 16, "bold"),
            bg=PAINEL,
            fg=VERDE,
            width=15
        )

        porcentagem.grid(row=i, column=2, pady=8)

        linhas[base] = {
            "quantidade": quantidade,
            "porcentagem": porcentagem
        }

    # TOTAL DE BASES
    total_label = tk.Label(
        resultado_frame,
        text="TOTAL DE BASES: 0/10",
        font=("Segoe UI", 12, "bold"),
        bg=PAINEL,
        fg=AZUL
    )

    total_label.pack(pady=15)

    # STATUS
    status = tk.Label(
        janela,
        text="Aguardando entrada de dados",
        font=("Segoe UI", 10),
        bg=FUNDO,
        fg="#A6ADC8"
    )

    status.pack(pady=5)

    # FUNÇÃO DE CONTAGEM
    def contar():

        resp = entrada.get().upper().strip()

        if resp == "":
            messagebox.showwarning(
                "Atenção",
                "Digite uma sequência de bases nitrogenadas!",
                parent=janela
            )
            entrada.focus_set()
            return

        if len(resp) > 10:
            messagebox.showerror(
                "Limite excedido",
                "A sequência deve possuir no máximo 10 bases!",
                parent=janela
            )

            status.config(
                text="Limite de 10 bases excedido",
                fg=VERMELHO
            )
            return

        # INICIALIZAÇÃO DAS VARIÁVEIS
        quanA = 0
        quanT = 0
        quanC = 0
        quanG = 0

        # CONTAGEM DAS BASES
        for letra in resp:

            if letra == "A":
                quanA += 1

            elif letra == "T":
                quanT += 1

            elif letra == "C":
                quanC += 1

            elif letra == "G":
                quanG += 1

            else:
                messagebox.showerror(
                    "Sequência inválida",
                    f"O caractere '{letra}' não é válido!\n\n"
                    "Utilize apenas A, T, C e G.",
                    parent=janela
                )

                status.config(
                    text="Erro na sequência informada",
                    fg=VERMELHO
                )

                entrada.focus_set()
                return

        # CÁLCULO DAS PORCENTAGENS
        porcA = quanA * 10
        porcT = quanT * 10
        porcC = quanC * 10
        porcG = quanG * 10

        # ATUALIZAÇÃO DOS RESULTADOS
        dados = {
            "A": (quanA, porcA),
            "T": (quanT, porcT),
            "C": (quanC, porcC),
            "G": (quanG, porcG)
        }

        for base, valores in dados.items():

            quantidade, porcentagem = valores

            linhas[base]["quantidade"].config(
                text=f"{quantidade}/10"
            )

            linhas[base]["porcentagem"].config(
                text=f"{porcentagem}%"
            )

        total_label.config(
            text=f"TOTAL DE BASES: {len(resp)}/10"
        )

        status.config(
            text="Contagem realizada com sucesso!",
            fg=VERDE
        )

    # FUNÇÃO LIMPAR
    def limpar():

        entrada.delete(0, tk.END)

        for base in linhas:

            linhas[base]["quantidade"].config(
                text="0"
            )

            linhas[base]["porcentagem"].config(
                text="0%"
            )

        total_label.config(
            text="TOTAL DE BASES: 0/10"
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

    botoes.pack(pady=15)

    ttk.Button(
        botoes,
        text="CONTAR BASES",
        style="Acao.TButton",
        command=contar
    ).pack(side="left", padx=10)

    ttk.Button(
        botoes,
        text="LIMPAR",
        style="Acao.TButton",
        command=limpar
    ).pack(side="left", padx=10)

    # ENTER PARA CONTAR
    entrada.bind(
        "<Return>",
        lambda event: contar()
    )

    # FOCO INICIAL
    entrada.focus_set()

    return janela


if __name__ == "__main__":

    raiz = tk.Tk()
    raiz.withdraw()

    iniciar_gui_ex3(raiz)

    raiz.mainloop()
