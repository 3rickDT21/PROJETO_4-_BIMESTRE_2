
import tkinter as tk
from tkinter import messagebox
import periodictable


def iniciar_gui_ex5(parent=None):

    # CORES DA INTERFACE
    FUNDO = "#1e1e1e"
    PAINEL = "#2d2d2d"
    AZUL = "#89B4FA"
    TEXTO = "#CDD6F4"
    VERDE = "#A6E3A1"
    VERMELHO = "#F38BA8"
    CINZA = "#45475A"

    # SUBNÍVEIS NA ORDEM DE PAULING
    SUBNIVEIS = [
        ("1s", 2),
        ("2s", 2), ("2p", 6),
        ("3s", 2), ("3p", 6),
        ("4s", 2), ("3d", 10), ("4p", 6),
        ("5s", 2), ("4d", 10), ("5p", 6),
        ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
        ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
    ]

    EXPOENTES = {
        1: "¹", 2: "²", 3: "³",
        4: "⁴", 5: "⁵", 6: "⁶",
        7: "⁷", 8: "⁸", 9: "⁹",
        10: "¹⁰", 11: "¹¹", 12: "¹²",
        13: "¹³", 14: "¹⁴"
    }

    # NOMES DOS ELEMENTOS EM PORTUGUÊS
    NOMES = {
        1: "Hidrogênio", 2: "Hélio",
        3: "Lítio", 4: "Berílio",
        5: "Boro", 6: "Carbono",
        7: "Nitrogênio", 8: "Oxigênio",
        9: "Flúor", 10: "Neônio",
        11: "Sódio", 12: "Magnésio",
        13: "Alumínio", 14: "Silício",
        15: "Fósforo", 16: "Enxofre",
        17: "Cloro", 18: "Argônio",
        19: "Potássio", 20: "Cálcio",
        21: "Escândio", 22: "Titânio",
        23: "Vanádio", 24: "Cromo",
        25: "Manganês", 26: "Ferro",
        27: "Cobalto", 28: "Níquel",
        29: "Cobre", 30: "Zinco",
        31: "Gálio", 32: "Germânio",
        33: "Arsênio", 34: "Selênio",
        35: "Bromo", 36: "Criptônio",
        37: "Rubídio", 38: "Estrôncio",
        39: "Ítrio", 40: "Zircônio",
        41: "Nióbio", 42: "Molibdênio",
        43: "Tecnécio", 44: "Rutênio",
        45: "Ródio", 46: "Paládio",
        47: "Prata", 48: "Cádmio",
        49: "Índio", 50: "Estanho",
        51: "Antimônio", 52: "Telúrio",
        53: "Iodo", 54: "Xenônio",
        55: "Césio", 56: "Bário",
        57: "Lantânio", 58: "Cério",
        59: "Praseodímio", 60: "Neodímio",
        61: "Promécio", 62: "Samário",
        63: "Európio", 64: "Gadolínio",
        65: "Térbio", 66: "Disprósio",
        67: "Hólmio", 68: "Érbio",
        69: "Túlio", 70: "Itérbio",
        71: "Lutécio", 72: "Háfnio",
        73: "Tântalo", 74: "Tungstênio",
        75: "Rênio", 76: "Ósmio",
        77: "Irídio", 78: "Platina",
        79: "Ouro", 80: "Mercúrio",
        81: "Tálio", 82: "Chumbo",
        83: "Bismuto", 84: "Polônio",
        85: "Astato", 86: "Radônio",
        87: "Frâncio", 88: "Rádio",
        89: "Actínio", 90: "Tório",
        91: "Protactínio", 92: "Urânio",
        93: "Netúnio", 94: "Plutônio",
        95: "Amerício", 96: "Cúrio",
        97: "Berquélio", 98: "Califórnio",
        99: "Einstênio", 100: "Férmio",
        101: "Mendelévio", 102: "Nobélio",
        103: "Laurêncio", 104: "Rutherfórdio",
        105: "Dúbnio", 106: "Seabórgio",
        107: "Bóhrio", 108: "Hássio",
        109: "Meitnério", 110: "Darmstádtio",
        111: "Roentgênio", 112: "Copernício",
        113: "Nihônio", 114: "Fleróvio",
        115: "Moscóvio", 116: "Livermório",
        117: "Tenessino", 118: "Oganessônio"
    }

    # JANELA
    janela = tk.Toplevel(parent) if parent else tk.Tk()

    janela.title("Calculadora do Diagrama de Pauling")
    janela.geometry("1100x750")
    janela.configure(bg=FUNDO)
    janela.resizable(False, False)

    # TÍTULO
    tk.Label(
        janela,
        text="⚛ DIAGRAMA DE PAULING",
        font=("Segoe UI", 25, "bold"),
        bg=FUNDO,
        fg=AZUL
    ).pack(pady=(20, 5))

    tk.Label(
        janela,
        text="Calculadora de distribuição eletrônica",
        font=("Segoe UI", 12),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 15))

    # ÁREA PRINCIPAL
    principal = tk.Frame(
        janela,
        bg=FUNDO
    )

    principal.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # PAINEL ESQUERDO
    painel = tk.Frame(
        principal,
        bg=PAINEL,
        width=340,
        padx=20,
        pady=20
    )

    painel.pack(
        side="left",
        fill="y",
        padx=(0, 15)
    )

    painel.pack_propagate(False)

    tk.Label(
        painel,
        text="CONSULTAR ELEMENTO",
        font=("Segoe UI", 14, "bold"),
        bg=PAINEL,
        fg=AZUL
    ).pack(pady=10)

    tk.Label(
        painel,
        text="Digite o número atômico:",
        font=("Segoe UI", 11),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w", pady=(15, 5))

    # ENTRADA
    entrada = tk.Entry(
        painel,
        font=("Consolas", 20, "bold"),
        bg=FUNDO,
        fg="white",
        insertbackground="white",
        justify="center",
        relief="flat"
    )

    entrada.pack(
        fill="x",
        ipady=10,
        pady=10
    )

    tk.Label(
        painel,
        text="Digite um valor entre 1 e 118",
        font=("Segoe UI", 9),
        bg=PAINEL,
        fg="#A6ADC8"
    ).pack()

    # INFORMAÇÕES DO ELEMENTO
    tk.Frame(
        painel,
        height=2,
        bg="#555555"
    ).pack(fill="x", pady=20)

    tk.Label(
        painel,
        text="ELEMENTO QUÍMICO",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=TEXTO
    ).pack()

    lbl_simbolo = tk.Label(
        painel,
        text="?",
        font=("Arial", 45, "bold"),
        bg=PAINEL,
        fg=VERDE
    )

    lbl_simbolo.pack(pady=5)

    lbl_nome = tk.Label(
        painel,
        text="Aguardando consulta...",
        font=("Segoe UI", 13, "bold"),
        bg=PAINEL,
        fg=TEXTO,
        wraplength=280
    )

    lbl_nome.pack(pady=5)

    lbl_numero = tk.Label(
        painel,
        text="Número atômico: --",
        font=("Segoe UI", 10),
        bg=PAINEL,
        fg=TEXTO
    )

    lbl_numero.pack(pady=5)

    # RESULTADO DA DISTRIBUIÇÃO
    tk.Frame(
        painel,
        height=2,
        bg="#555555"
    ).pack(fill="x", pady=15)

    tk.Label(
        painel,
        text="DISTRIBUIÇÃO ELETRÔNICA",
        font=("Segoe UI", 11, "bold"),
        bg=PAINEL,
        fg=AZUL
    ).pack()

    resultado = tk.Label(
        painel,
        text="Aguardando cálculo...",
        font=("Consolas", 12, "bold"),
        bg=PAINEL,
        fg=VERDE,
        wraplength=290,
        justify="center"
    )

    resultado.pack(pady=15)

    # STATUS
    status = tk.Label(
        painel,
        text="Aguardando entrada de dados",
        font=("Segoe UI", 9),
        bg=PAINEL,
        fg="#A6ADC8",
        wraplength=280
    )

    status.pack(pady=5)

    # PAINEL DO DIAGRAMA
    diagrama_frame = tk.Frame(
        principal,
        bg=PAINEL,
        padx=15,
        pady=15
    )

    diagrama_frame.pack(
        side="right",
        fill="both",
        expand=True
    )

    tk.Label(
        diagrama_frame,
        text="DIAGRAMA DE PAULING",
        font=("Segoe UI", 16, "bold"),
        bg=PAINEL,
        fg=AZUL
    ).pack(pady=(5, 10))

    tk.Label(
        diagrama_frame,
        text="Os subníveis preenchidos serão destacados",
        font=("Segoe UI", 10),
        bg=PAINEL,
        fg=TEXTO
    ).pack(pady=(0, 10))

    # CANVAS DO DIAGRAMA
    canvas = tk.Canvas(
        diagrama_frame,
        width=650,
        height=465,
        bg=FUNDO,
        highlightthickness=0
    )

    canvas.pack(pady=5)

    # POSIÇÕES DOS SUBNÍVEIS
    COLUNAS = {
        "s": 0,
        "p": 1,
        "d": 2,
        "f": 3
    }

    # COORDENADAS
    X_INICIAL = 95
    Y_INICIAL = 35
    LARGURA = 90
    ALTURA = 45
    ESPACO_X = 30
    ESPACO_Y = 17

    # FUNÇÃO DE POSICIONAMENTO
    def posicao(subnivel):

        n = int(subnivel[0])
        letra = subnivel[1]

        coluna = COLUNAS[letra]

        x = X_INICIAL + coluna * (LARGURA + ESPACO_X)
        y = Y_INICIAL + (n - 1) * (ALTURA + ESPACO_Y)

        return x, y

    # DESENHAR DIAGRAMA
    def desenhar_diagrama(distribuicao=None):

        if distribuicao is None:
            distribuicao = {}

        canvas.delete("all")

        # CABEÇALHOS
        for letra, coluna in COLUNAS.items():

            x = X_INICIAL + coluna * (LARGURA + ESPACO_X)

            canvas.create_text(
                x + LARGURA / 2,
                15,
                text=letra.upper(),
                fill=AZUL,
                font=("Arial", 11, "bold")
            )

        # CONECTORES DA ORDEM DE PAULING
        centros = []

        for subnivel, capacidade in SUBNIVEIS:

            x, y = posicao(subnivel)

            centros.append(
                (x + LARGURA / 2, y + ALTURA / 2)
            )

        for i in range(len(centros) - 1):

            x1, y1 = centros[i]
            x2, y2 = centros[i + 1]

            canvas.create_line(
                x1, y1,
                x2, y2,
                fill="#555555",
                width=1,
                arrow=tk.LAST,
                arrowshape=(7, 8, 3)
            )

        # QUADRINHOS DOS SUBNÍVEIS
        for subnivel, capacidade in SUBNIVEIS:

            x, y = posicao(subnivel)

            qtd = distribuicao.get(subnivel, 0)

            if qtd == 0:
                cor = CINZA
                cor_texto = TEXTO

            elif qtd == capacidade:
                cor = VERDE
                cor_texto = FUNDO

            else:
                cor = AZUL
                cor_texto = FUNDO

            # BRILHO VISUAL DO ÚLTIMO SUBNÍVEL
            if qtd > 0 and subnivel == ultimo_subnivel(distribuicao):

                canvas.create_rectangle(
                    x - 5,
                    y - 5,
                    x + LARGURA + 5,
                    y + ALTURA + 5,
                    fill="",
                    outline="#89B4FA",
                    width=3
                )

            # QUADRINHO
            canvas.create_rectangle(
                x,
                y,
                x + LARGURA,
                y + ALTURA,
                fill=cor,
                outline="#ffffff" if qtd > 0 else "#666666",
                width=2 if qtd > 0 else 1
            )

            # NOME DO SUBNÍVEL
            texto = subnivel

            if qtd > 0:
                texto += EXPOENTES[qtd]

            canvas.create_text(
                x + LARGURA / 2,
                y + ALTURA / 2,
                text=texto,
                fill=cor_texto,
                font=("Arial", 15, "bold")
            )

        # LEGENDA
        canvas.create_rectangle(
            25, 430, 43, 448,
            fill=VERDE,
            outline=""
        )

        canvas.create_text(
            90, 439,
            text="Preenchido",
            fill=TEXTO,
            font=("Arial", 9),
            anchor="w"
        )

        canvas.create_rectangle(
            210, 430, 228, 448,
            fill=AZUL,
            outline=""
        )

        canvas.create_text(
            280, 439,
            text="Último subnível",
            fill=TEXTO,
            font=("Arial", 9),
            anchor="w"
        )

        canvas.create_rectangle(
            425, 430, 443, 448,
            fill=CINZA,
            outline=""
        )

        canvas.create_text(
            455, 439,
            text="Não preenchido",
            fill=TEXTO,
            font=("Arial", 9),
            anchor="w"
        )

    # IDENTIFICAR ÚLTIMO SUBNÍVEL
    def ultimo_subnivel(distribuicao):

        preenchidos = [
            nome for nome, qtd in distribuicao.items()
            if qtd > 0
        ]

        return preenchidos[-1] if preenchidos else None

    # CALCULAR DISTRIBUIÇÃO
    def distribuicao_pauling(z):

        elemento = periodictable.elements[z]

        eletrons = z

        distribuicao = {}

        for subnivel, capacidade in SUBNIVEIS:

            if eletrons <= 0:
                break

            qtd = min(eletrons, capacidade)

            distribuicao[subnivel] = qtd

            eletrons -= qtd

        return elemento, distribuicao

    # FUNÇÃO CALCULAR
    def calcular():

        entrada_numero = entrada.get().strip()

        if entrada_numero == "":
            messagebox.showwarning(
                "Atenção",
                "Digite um número atômico!"
            )
            entrada.focus_set()
            return

        try:

            z = int(entrada_numero)

            if z < 1 or z > 118:

                messagebox.showerror(
                    "Número inválido",
                    "Digite um número entre 1 e 118!"
                )

                status.config(
                    text="Número atômico inválido!",
                    fg=VERMELHO
                )

                entrada.focus_set()
                return

            # DISTRIBUIÇÃO
            elemento, distribuicao = distribuicao_pauling(z)

            # RESULTADO EM TEXTO
            partes = []

            for subnivel, capacidade in SUBNIVEIS:

                if subnivel in distribuicao:

                    qtd = distribuicao[subnivel]

                    partes.append(
                        f"{subnivel}{EXPOENTES[qtd]}"
                    )

            texto_distribuicao = " ".join(partes)

            # NOME EM PORTUGUÊS
            nome = NOMES.get(
                z,
                elemento.name.capitalize()
            )

            # ATUALIZAR ELEMENTO
            lbl_simbolo.config(
                text=elemento.symbol
            )

            lbl_nome.config(
                text=nome
            )

            lbl_numero.config(
                text=f"Número atômico: {z}"
            )

            # ATUALIZAR DISTRIBUIÇÃO
            resultado.config(
                text=texto_distribuicao
            )

            # DESENHAR DESTAQUES
            desenhar_diagrama(distribuicao)

            status.config(
                text="Distribuição calculada com sucesso!",
                fg=VERDE
            )

        except ValueError:

            messagebox.showerror(
                "Erro",
                "Digite apenas números inteiros!"
            )

            status.config(
                text="Entrada inválida!",
                fg=VERMELHO
            )

            entrada.focus_set()

    # FUNÇÃO LIMPAR
    def limpar():

        entrada.delete(0, tk.END)

        lbl_simbolo.config(text="?")

        lbl_nome.config(
            text="Aguardando consulta..."
        )

        lbl_numero.config(
            text="Número atômico: --"
        )

        resultado.config(
            text="Aguardando cálculo..."
        )

        status.config(
            text="Aguardando entrada de dados",
            fg="#A6ADC8"
        )

        desenhar_diagrama()

        entrada.focus_set()

    # BOTÕES
    botoes = tk.Frame(
        painel,
        bg=PAINEL
    )

    botoes.pack(pady=15)

    tk.Button(
        botoes,
        text="CALCULAR",
        command=calcular,
        bg=AZUL,
        fg=FUNDO,
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=10
    ).pack(fill="x", pady=5)

    tk.Button(
        botoes,
        text="LIMPAR",
        command=limpar,
        bg="#555555",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=10
    ).pack(fill="x", pady=5)

    # ENTER PARA CALCULAR
    entrada.bind(
        "<Return>",
        lambda event: calcular()
    )

    # DESENHAR DIAGRAMA INICIAL
    desenhar_diagrama()

    entrada.focus_set()

    return janela


if __name__ == "__main__":

    iniciar_gui_ex5().mainloop()


