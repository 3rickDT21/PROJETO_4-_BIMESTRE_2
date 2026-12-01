
import tkinter as tk
from tkinter import messagebox
import pandas as pd
from mendeleev.fetch import fetch_table
import periodictable


def iniciar_gui_ex4(parent=None):

    # CARREGAR DADOS DA TABELA PERIÓDICA
    df = fetch_table('elements')
    series_df = fetch_table('series').set_index('id')['name'].to_dict()

    # CORES ORIGINAIS DOS ELEMENTOS
    CORES = {
        'Nonmetals': '#a1d99b',
        'Noble gases': '#9ecae1',
        'Alkali metals': '#fc9272',
        'Alkaline earth metals': '#fdae6b',
        'Metalloids': '#bcbddc',
        'Halogens': '#7fcdbb',
        'Transition metals': '#fee090',
        'Post-transition metals': '#d9d9d9',
        'Lanthanides': '#fa9fb5',
        'Actinides': '#f768a1'
    }

    # CORES DA INTERFACE
    FUNDO = "#1e1e1e"
    PAINEL = "#2d2d2d"
    TEXTO = "#cccccc"
    VERDE = "#a1d99b"
    AZUL = "#4a90e2"
    VERMELHO = "#fc9272"

    # JANELA PRINCIPAL
    janela = tk.Toplevel(parent) if parent else tk.Tk()

    janela.title("Tabela Periódica e Massa Molecular do Erick")
    janela.configure(bg=FUNDO)
    janela.resizable(False, False)

    LARGURA = 1450
    ALTURA = 850

    # CENTRALIZAR JANELA NA TELA
    janela.update_idletasks()

    x = (janela.winfo_screenwidth() - LARGURA) // 2
    y = (janela.winfo_screenheight() - ALTURA) // 2

    janela.geometry(f"{LARGURA}x{ALTURA}+{x}+{y}")

    # TÍTULO
    tk.Label(
        janela,
        text="TABELA PERIÓDICA",
        font=("Arial", 25, "bold"),
        bg=FUNDO,
        fg="#89B4FA"
    ).pack(pady=(15, 0))

    tk.Label(
        janela,
        text="Consulte os elementos e calcule a massa molecular",
        font=("Arial", 11),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 15))

    # ÁREA PRINCIPAL
    area = tk.Frame(
        janela,
        bg=FUNDO
    )

    area.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # CONFIGURAÇÃO DAS COLUNAS
    area.grid_columnconfigure(0, weight=1)
    area.grid_columnconfigure(1, weight=0)
    area.grid_rowconfigure(0, weight=1)

    # ÁREA DA TABELA
    tabela_frame = tk.Frame(
        area,
        bg=FUNDO
    )

    tabela_frame.grid(
        row=0,
        column=0,
        sticky="n",
        padx=15,
        pady=10
    )

    # PAINEL LATERAL
    painel = tk.Frame(
        area,
        bg=PAINEL,
        width=320,
        padx=20,
        pady=15
    )

    painel.grid(
        row=0,
        column=1,
        sticky="nsew",
        padx=15,
        pady=10
    )

    painel.grid_propagate(False)

    # INFORMAÇÕES DO ELEMENTO
    tk.Label(
        painel,
        text="INFORMAÇÕES DO ELEMENTO",
        font=("Arial", 13, "bold"),
        bg=PAINEL,
        fg="#89B4FA"
    ).pack(pady=(5, 10))

    lbl_simbolo = tk.Label(
        painel,
        text="?",
        font=("Arial", 48, "bold"),
        bg=PAINEL,
        fg="white"
    )

    lbl_simbolo.pack(pady=(5, 0))

    lbl_nome = tk.Label(
        painel,
        text="Clique em um elemento",
        font=("Arial", 13, "bold"),
        bg=PAINEL,
        fg=TEXTO
    )

    lbl_nome.pack(pady=(0, 15))

    lbl_info = tk.Label(
        painel,
        text="",
        font=("Arial", 10),
        bg=PAINEL,
        fg="white",
        justify="left",
        wraplength=280
    )

    lbl_info.pack(anchor="w")

    # FUNÇÃO PARA MOSTRAR DETALHES
    def mostrar_detalhes(el):

        lbl_simbolo.config(
            text=el.get('symbol', '?')
        )

        lbl_nome.config(
            text=f"{el.get('atomic_number', '')} - {el.get('name', '')}"
        )

        massa = (
            f"{el['atomic_weight']:.3f} u"
            if pd.notna(el.get('atomic_weight'))
            else "N/A"
        )

        grupo = (
            int(el['group_id'])
            if pd.notna(el.get('group_id'))
            else "N/A"
        )

        periodo = el.get('period', 'N/A')

        densidade = (
            f"{el['density']} g/cm³"
            if pd.notna(el.get('density'))
            else "N/A"
        )

        en_pauling = (
            el['en_pauling']
            if pd.notna(el.get('en_pauling'))
            else "N/A"
        )

        econf = el.get('econf', 'N/A')

        texto = (
            f"Massa atômica: {massa}\n\n"
            f"Grupo: {grupo}\n"
            f"Período: {periodo}\n"
            f"Densidade: {densidade}\n"
            f"Eletronegatividade: {en_pauling}\n\n"
            f"Configuração eletrônica:\n{econf}"
        )

        lbl_info.config(text=texto)

    # SEPARADOR
    tk.Frame(
        painel,
        height=2,
        bg="#555555"
    ).pack(fill="x", pady=15)

    # ÁREA DE CÁLCULO MOLECULAR
    tk.Label(
        painel,
        text="CALCULAR MASSA MOLECULAR",
        font=("Arial", 12, "bold"),
        bg=PAINEL,
        fg="#89B4FA"
    ).pack(anchor="w", pady=5)

    tk.Label(
        painel,
        text="Digite uma fórmula química:",
        font=("Arial", 10),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w", pady=5)

    entrada_mol = tk.Entry(
        painel,
        font=("Consolas", 15, "bold"),
        bg=FUNDO,
        fg="white",
        insertbackground="white",
        relief="flat",
        justify="center"
    )

    entrada_mol.pack(fill="x", pady=8, ipady=8)

    entrada_mol.insert(0, "Ca3(PO4)2")

    tk.Label(
        painel,
        text="Exemplos: H2O | H2CO3\nCa(OH)2 | Ca3(PO4)2",
        font=("Arial", 9),
        bg=PAINEL,
        fg="#aaaaaa",
        justify="left"
    ).pack(anchor="w", pady=5)

    # RESULTADO DO CÁLCULO
    resultado_frame = tk.Frame(
        painel,
        bg=FUNDO,
        padx=12,
        pady=12
    )

    resultado_frame.pack(fill="x", pady=10)

    tk.Label(
        resultado_frame,
        text="RESULTADO",
        font=("Arial", 11, "bold"),
        bg=FUNDO,
        fg=TEXTO
    ).pack(anchor="w")

    lbl_mol_res = tk.Label(
        resultado_frame,
        text="Aguardando fórmula...",
        font=("Arial", 11, "bold"),
        bg=FUNDO,
        fg=VERDE,
        justify="left",
        wraplength=255
    )

    lbl_mol_res.pack(anchor="w", pady=10)

    # FUNÇÃO PARA CALCULAR A MOLÉCULA
    def calcular_molecula():

        texto_formula = entrada_mol.get().strip()

        if texto_formula == "":
            messagebox.showwarning(
                "Atenção",
                "Digite uma fórmula química!"
            )
            entrada_mol.focus_set()
            return

        try:

            mol = periodictable.formula(texto_formula)

            composicao = ", ".join(
                [
                    f"{el.symbol}: {qtd}"
                    for el, qtd in mol.atoms.items()
                ]
            )

            lbl_mol_res.config(
                text=(
                    f"Massa molar:\n"
                    f"{mol.mass:.3f} g/mol\n\n"
                    f"Composição:\n{composicao}"
                ),
                fg=VERDE
            )

        except Exception:

            lbl_mol_res.config(
                text="Fórmula inválida!\n\nExemplos:\nH2O, H2CO3, Ca(OH)2",
                fg=VERMELHO
            )

    # BOTÃO CALCULAR
    btn_calc = tk.Button(
        painel,
        text="CALCULAR MOLÉCULA",
        command=calcular_molecula,
        bg=AZUL,
        fg="white",
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2",
        pady=9
    )

    btn_calc.pack(fill="x", pady=5)

    # FUNÇÃO LIMPAR
    def limpar():

        entrada_mol.delete(0, tk.END)

        lbl_mol_res.config(
            text="Aguardando fórmula...",
            fg=VERDE
        )

        entrada_mol.focus_set()

    btn_limpar = tk.Button(
        painel,
        text="LIMPAR",
        command=limpar,
        bg="#555555",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        pady=7
    )

    btn_limpar.pack(fill="x", pady=5)

    # ENTER PARA CALCULAR
    entrada_mol.bind(
        "<Return>",
        lambda event: calcular_molecula()
    )

    # TÍTULO DA TABELA
    tk.Label(
        tabela_frame,
        text="CLIQUE EM UM ELEMENTO PARA CONSULTAR",
        font=("Arial", 10, "bold"),
        bg=FUNDO,
        fg=TEXTO
    ).grid(
        row=0,
        column=0,
        columnspan=19,
        pady=12
    )

    # MONTAGEM DA TABELA PERIÓDICA
    for _, el in df.iterrows():

        z = int(el['atomic_number'])

        linha = int(el['period'])

        coluna = (
            int(el['group_id'])
            if pd.notna(el['group_id'])
            else 0
        )

        # POSIÇÃO DOS LANTANÍDEOS
        if 57 <= z <= 71:

            linha = 8
            coluna = (z - 57) + 3

        # POSIÇÃO DOS ACTINÍDEOS
        elif 89 <= z <= 103:

            linha = 9
            coluna = (z - 89) + 3

        nome_serie = series_df.get(
            el.get('series_id'),
            ''
        )

        cor = CORES.get(
            nome_serie,
            '#e0e0e0'
        )

        btn = tk.Button(
            tabela_frame,
            text=f"{z}\n{el['symbol']}",
            width=4,
            height=2,
            bg=cor,
            fg="#1e1e1e",
            activebackground="#ffffff",
            font=("Arial", 9, "bold"),
            relief="flat",
            cursor="hand2",
            command=lambda e=el: mostrar_detalhes(e)
        )

        btn.grid(
            row=linha,
            column=coluna,
            padx=2,
            pady=3
        )

    # IDENTIFICAÇÃO DAS SÉRIES
    legenda = tk.Frame(
        tabela_frame,
        bg=FUNDO
    )

    legenda.grid(
        row=10,
        column=0,
        columnspan=19,
        pady=15,
        sticky="n"
    )

    for nome, cor in CORES.items():

        item = tk.Frame(
            legenda,
            bg=FUNDO
        )

        item.pack(
            anchor="w",
            pady=2
        )

        tk.Label(
            item,
            text="   ",
            bg=cor
        ).pack(side="left", padx=5)

        tk.Label(
            item,
            text=nome,
            font=("Arial", 9),
            bg=FUNDO,
            fg=TEXTO
        ).pack(side="left")

    return janela


if __name__ == "__main__":

    iniciar_gui_ex4().mainloop()
