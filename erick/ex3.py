
import tkinter as tk
from tkinter import ttk, messagebox


def iniciar_gui_ex3(parent=None):

    janela = tk.Toplevel(parent)
    janela.title("Calculadora de Bases Nitrogenadas")
    janela.geometry("850x650")
    janela.configure(bg="#1E1E2E")
    janela.resizable(False, False)

    # Cores
    FUNDO = "#1E1E2E"
    PAINEL = "#313244"
    AZUL = "#89B4FA"
    TEXTO = "#CDD6F4"
    VERDE = "#A6E3A1"
    VERMELHO = "#F38BA8"

    # Estilo
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Calcular.TButton",
        background=AZUL,
        foreground=FUNDO,
        font=("Segoe UI", 12, "bold"),
        padding=12,
        borderwidth=0
    )

    style.map(
        "Calcular.TButton",
        background=[("active", "#B4BEFE")]
    )

    # Título
    tk.Label(
        janela,
        text="🧬 BASES NITROGENADAS",
        font=("Segoe UI", 25, "bold"),
        bg=FUNDO,
        fg=AZUL
    ).pack(pady=(30, 5))

    tk.Label(
        janela,
        text="Calculadora de composição genética",
        font=("Segoe UI", 12),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 25))

    # Painel de entrada
    entrada_frame = tk.Frame(
        janela,
        bg=PAINEL,
        padx=25,
        pady=20
    )

    entrada_frame.pack(padx=40, fill="x")

    tk.Label(
        entrada_frame,
        text="DIGITE UMA SEQUÊNCIA DE BASES NITROGENADAS",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w")

    entrada = tk.Entry(
        entrada_frame,
        font=("Consolas", 20, "bold"),
        bg="#45475A",
        fg="white",
        insertbackground="white",
        justify="center",
        relief="flat"
    )

    entrada.pack(fill="x", pady=15, ipady=10)

    tk.Label(
        entrada_frame,
        text="Utilize apenas A, T, C e G • Máximo de 10 bases",
        font=("Segoe UI", 10),
        bg=PAINEL,
        fg="#A6ADC8"
    ).pack()

    # Painel de resultados
    resultado_frame = tk.Frame(
        janela,
        bg=FUNDO,
        padx=40,
        pady=20
    )

    resultado_frame.pack(fill="both", expand=True)

    tk.Label(
        resultado_frame,
        text="RESULTADOS DA ANÁLISE",
        font=("Segoe UI", 15, "bold"),
        bg=FUNDO,
        fg=AZUL
    ).pack(anchor="w", pady=(0, 15))

    cores = {
        "A": "#89B4FA",
        "T": "#F38BA8",
        "C": "#A6E3A1",
        "G": "#FAB387"
    }

    resultados = {}

    for base in ["A", "T", "C", "G"]:

        linha = tk.Frame(
            resultado_frame,
            bg=PAINEL,
            padx=15,
            pady=12
        )

        linha.pack(fill="x", pady=6)

        topo = tk.Frame(linha, bg=PAINEL)
        topo.pack(fill="x")

        tk.Label(
            topo,
            text=base,
            font=("Segoe UI", 17, "bold"),
            bg=PAINEL,
            fg=cores[base],
            width=3
        ).pack(side="left")

        quantidade = tk.Label(
            topo,
            text="0 ocorrências",
            font=("Segoe UI", 11),
            bg=PAINEL,
            fg=TEXTO
        )

        quantidade.pack(side="left", padx=10)

        porcentagem = tk.Label(
            topo,
            text="0%",
            font=("Segoe UI", 12, "bold"),
            bg=PAINEL,
            fg=cores[base]
        )

        porcentagem.pack(side="right")

        barra_fundo = tk.Frame(
            linha,
            bg="#45475A",
            height=10
        )

        barra_fundo.pack(fill="x", pady=(10, 0))
        barra_fundo.pack_propagate(False)

        barra = tk.Frame(
            barra_fundo,
            bg=cores[base],
            width=0
        )

        barra.pack(side="left", fill="y")

        resultados[base] = {
            "quantidade": quantidade,
            "porcentagem": porcentagem,
            "barra": barra,
            "fundo": barra_fundo
        }

    # Função de cálculo
    def calcular():

        resp = entrada.get().upper().strip()

        if not resp:
            messagebox.showwarning(
                "Atenção",
                "Digite uma sequência de bases nitrogenadas!"
            )
            return

        if len(resp) > 10:
            messagebox.showerror(
                "Erro",
                "A sequência deve ter no máximo 10 bases!"
            )
            return

        if any(letra not in "ATCG" for letra in resp):
            messagebox.showerror(
                "Erro",
                "Utilize somente as bases A, T, C e G!"
            )
            return

        # Contagem das bases
        quanA = 0
        quanT = 0
        quanC = 0
        quanG = 0

        porcA = 0
        porcT = 0
        porcC = 0
        porcG = 0

        for letra in resp:

            if letra == "A":
                quanA += 1
                porcA += 10

            elif letra == "T":
                quanT += 1
                porcT += 10

            elif letra == "C":
                quanC += 1
                porcC += 10

            elif letra == "G":
                quanG += 1
                porcG += 10

        quantidades = {
            "A": quanA,
            "T": quanT,
            "C": quanC,
            "G": quanG
        }

        porcentagens = {
            "A": porcA,
            "T": porcT,
            "C": porcC,
            "G": porcG
        }

        # Atualização dos resultados
        for base in ["A", "T", "C", "G"]:

            qtd = quantidades[base]
            porc = porcentagens[base]

            resultados[base]["quantidade"].config(
                text=f"{qtd} ocorrências"
            )

            resultados[base]["porcentagem"].config(
                text=f"{porc}%"
            )

            largura = resultados[base]["fundo"].winfo_width()

            resultados[base]["barra"].config(
                width=int(largura * porc / 100)
            )

    # Limpar
    def limpar():

        entrada.delete(0, tk.END)

        for base in ["A", "T", "C", "G"]:

            resultados[base]["quantidade"].config(
                text="0 ocorrências"
            )

            resultados[base]["porcentagem"].config(
                text="0%"
            )

            resultados[base]["barra"].config(width=0)

    # Botões
    botoes = tk.Frame(
        janela,
        bg=FUNDO
    )

    botoes.pack(pady=15)

    ttk.Button(
        botoes,
        text="CALCULAR",
        style="Calcular.TButton",
        command=calcular
    ).pack(side="left", padx=10)

    ttk.Button(
        botoes,
        text="LIMPAR",
        style="Calcular.TButton",
        command=limpar
    ).pack(side="left", padx=10)

    tk.Label(
        janela,
        text="Projeto de Química • Bases Nitrogenadas",
        font=("Segoe UI", 9),
        bg=FUNDO,
        fg="#6C7086"
    ).pack(pady=10)


if __name__ == "__main__":
    iniciar_gui_ex3()
