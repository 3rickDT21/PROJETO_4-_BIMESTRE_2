
import tkinter as tk
from tkinter import messagebox
import pandas as pd
import periodictable
import math

from mendeleev.fetch import fetch_table
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def iniciar_gui_ex4(parent=None):

    # CARREGAR DADOS
    df = fetch_table("elements")
    series_df = fetch_table("series").set_index("id")["name"].to_dict()

    # CORES DOS ELEMENTOS
    CORES = {
        "Nonmetals": "#a1d99b",
        "Noble gases": "#9ecae1",
        "Alkali metals": "#fc9272",
        "Alkaline earth metals": "#fdae6b",
        "Metalloids": "#bcbddc",
        "Halogens": "#7fcdbb",
        "Transition metals": "#fee090",
        "Post-transition metals": "#d9d9d9",
        "Lanthanides": "#fa9fb5",
        "Actinides": "#f768a1"
    }

    # CORES DA INTERFACE
    FUNDO = "#1e1e1e"
    PAINEL = "#2d2d2d"
    TEXTO = "#cccccc"
    VERDE = "#a1d99b"
    AZUL = "#4a90e2"
    VERMELHO = "#fc9272"

    # JANELA
    janela = tk.Toplevel(parent) if parent else tk.Tk()

    janela.title("Tabela Periódica e Massa Molecular")
    janela.configure(bg=FUNDO)
    janela.resizable(False, False)

    LARGURA = 1500
    ALTURA = 1150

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
    ).pack(pady=(12, 2))

    tk.Label(
        janela,
        text="Consulte os elementos e calcule a massa molecular",
        font=("Arial", 11),
        bg=FUNDO,
        fg=TEXTO
    ).pack(pady=(0, 12))

    # ÁREA PRINCIPAL
    area = tk.Frame(janela, bg=FUNDO)
    area.pack(expand=True, padx=20, pady=5)

    area.grid_columnconfigure(0, weight=1)
    area.grid_columnconfigure(1, weight=0)

    # TABELA PERIÓDICA
    tabela_frame = tk.Frame(area, bg=FUNDO)

    tabela_frame.grid(
        row=0,
        column=0,
        padx=(5, 15),
        pady=5,
        sticky="n"
    )

    # PAINEL LATERAL
    painel = tk.Frame(
        area,
        bg=PAINEL,
        width=310,
        height=680,
        padx=18,
        pady=12
    )

    painel.grid(
        row=0,
        column=1,
        padx=5,
        pady=5,
        sticky="n"
    )

    painel.grid_propagate(False)

    # INFORMAÇÕES DO ELEMENTO
    tk.Label(
        painel,
        text="INFORMAÇÕES DO ELEMENTO",
        font=("Arial", 12, "bold"),
        bg=PAINEL,
        fg="#89B4FA"
    ).pack(pady=(3, 5))

    lbl_simbolo = tk.Label(
        painel,
        text="?",
        font=("Arial", 42, "bold"),
        bg=PAINEL,
        fg="white"
    )

    lbl_simbolo.pack(pady=0)

    lbl_nome = tk.Label(
        painel,
        text="Selecione um elemento",
        font=("Arial", 12, "bold"),
        bg=PAINEL,
        fg=TEXTO
    )

    lbl_nome.pack(pady=(0, 8))

    lbl_info = tk.Label(
        painel,
        text="",
        font=("Arial", 10),
        bg=PAINEL,
        fg="white",
        justify="left",
        wraplength=270
    )

    lbl_info.pack(anchor="w")

    # SEPARADOR
    tk.Frame(
        painel,
        height=2,
        bg="#555555"
    ).pack(fill="x", pady=10)

    # CÁLCULO MOLECULAR
    tk.Label(
        painel,
        text="CALCULAR MASSA MOLECULAR",
        font=("Arial", 11, "bold"),
        bg=PAINEL,
        fg="#89B4FA"
    ).pack(anchor="w", pady=4)

    tk.Label(
        painel,
        text="Digite uma fórmula química:",
        font=("Arial", 9),
        bg=PAINEL,
        fg=TEXTO
    ).pack(anchor="w", pady=3)

    entrada_mol = tk.Entry(
        painel,
        font=("Consolas", 14, "bold"),
        bg=FUNDO,
        fg="white",
        insertbackground="white",
        relief="flat",
        justify="center"
    )

    entrada_mol.pack(fill="x", pady=5, ipady=7)
    entrada_mol.insert(0, "Ca3(PO4)2")

    tk.Label(
        painel,
        text="Exemplos: H2O | H2CO3 | Ca(OH)2",
        font=("Arial", 8),
        bg=PAINEL,
        fg="#aaaaaa"
    ).pack(anchor="w", pady=3)

    # RESULTADO
    resultado_frame = tk.Frame(
        painel,
        bg=FUNDO,
        padx=10,
        pady=8
    )

    resultado_frame.pack(fill="x", pady=8)

    tk.Label(
        resultado_frame,
        text="RESULTADO",
        font=("Arial", 10, "bold"),
        bg=FUNDO,
        fg=TEXTO
    ).pack(anchor="w")

    lbl_mol_res = tk.Label(
        resultado_frame,
        text="Aguardando fórmula...",
        font=("Arial", 10, "bold"),
        bg=FUNDO,
        fg=VERDE,
        justify="left",
        wraplength=260
    )

    lbl_mol_res.pack(anchor="w", pady=5)

    # CALCULAR MOLÉCULA
    def calcular_molecula():

        texto_formula = entrada_mol.get().strip()

        if not texto_formula:

            messagebox.showwarning(
                "Atenção",
                "Digite uma fórmula química!"
            )

            entrada_mol.focus_set()
            return

        try:

            mol = periodictable.formula(texto_formula)

            composicao = ", ".join(
                f"{el.symbol}: {qtd}"
                for el, qtd in mol.atoms.items()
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
                text="Fórmula inválida!\nExemplos: H2O, H2CO3, Ca(OH)2",
                fg=VERMELHO
            )

    # BOTÃO CALCULAR
    tk.Button(
        painel,
        text="CALCULAR MOLÉCULA",
        command=calcular_molecula,
        bg=AZUL,
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        pady=7
    ).pack(fill="x", pady=3)

    # LIMPAR
    def limpar():

        entrada_mol.delete(0, tk.END)

        lbl_mol_res.config(
            text="Aguardando fórmula...",
            fg=VERDE
        )

        entrada_mol.focus_set()

    tk.Button(
        painel,
        text="LIMPAR",
        command=limpar,
        bg="#555555",
        fg="white",
        font=("Arial", 9, "bold"),
        relief="flat",
        cursor="hand2",
        pady=6
    ).pack(fill="x", pady=3)

    entrada_mol.bind(
        "<Return>",
        lambda evento: calcular_molecula()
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
        columnspan=18,
        pady=8
    )

    # MODELO ATÔMICO 3D
    quadro_atomico = tk.Frame(
        tabela_frame,
        bg=PAINEL,
        padx=15,
        pady=12
    )

    # INFORMAÇÕES DO ELEMENTO
    def mostrar_detalhes(el):

        lbl_simbolo.config(
            text=el.get("symbol", "?")
        )

        lbl_nome.config(
            text=f"{el.get('atomic_number', '')} - {el.get('name', '')}"
        )

        massa = (
            f"{el['atomic_weight']:.3f} u"
            if pd.notna(el.get("atomic_weight"))
            else "N/A"
        )

        grupo = (
            int(el["group_id"])
            if pd.notna(el.get("group_id"))
            else "N/A"
        )

        periodo = el.get("period", "N/A")

        densidade = (
            f"{el['density']} g/cm³"
            if pd.notna(el.get("density"))
            else "N/A"
        )

        en_pauling = (
            el["en_pauling"]
            if pd.notna(el.get("en_pauling"))
            else "N/A"
        )

        econf = el.get("econf", "N/A")

        texto = (
            f"Massa atômica: {massa}\n"
            f"Grupo: {grupo}\n"
            f"Período: {periodo}\n"
            f"Densidade: {densidade}\n"
            f"Eletronegatividade: {en_pauling}\n\n"
            f"Configuração eletrônica:\n{econf}"
        )

        lbl_info.config(text=texto)

        atualizar_modelo_atomico(el)

    # TABELA PERIÓDICA
    for _, el in df.iterrows():

        z = int(el["atomic_number"])

        linha = int(el["period"])

        coluna = (
            int(el["group_id"])
            if pd.notna(el["group_id"])
            else 0
        )

        if 57 <= z <= 71:

            linha = 8
            coluna = (z - 57) + 3

        elif 89 <= z <= 103:

            linha = 9
            coluna = (z - 89) + 3

        nome_serie = series_df.get(
            el.get("series_id"),
            ""
        )

        cor = CORES.get(
            nome_serie,
            "#e0e0e0"
        )

        tk.Button(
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
        ).grid(
            row=linha,
            column=coluna,
            padx=2,
            pady=2
        )

    # LEGENDA
    legenda = tk.Frame(
        tabela_frame,
        bg=FUNDO
    )

    legenda.grid(
        row=10,
        column=0,
        columnspan=18,
        pady=7
    )

    for i, (nome, cor) in enumerate(CORES.items()):

        linha = i // 5
        coluna = i % 5

        item = tk.Frame(
            legenda,
            bg=FUNDO
        )

        item.grid(
            row=linha,
            column=coluna,
            padx=5,
            pady=3,
            sticky="w"
        )

        tk.Label(
            item,
            text="  ",
            bg=cor
        ).pack(side="left", padx=3)

        tk.Label(
            item,
            text=nome,
            font=("Arial", 7),
            bg=FUNDO,
            fg=TEXTO
        ).pack(side="left")

    # POSIÇÃO DO MODELO ATÔMICO
    quadro_atomico.grid(
        row=11,
        column=0,
        columnspan=18,
        sticky="ew",
        pady=(8, 0)
    )

    tk.Label(
        quadro_atomico,
        text="MODELO ATÔMICO 3D",
        font=("Arial", 15, "bold"),
        bg=PAINEL,
        fg="#89B4FA"
    ).pack(pady=(0, 5))

    lbl_elemento_atomico = tk.Label(
        quadro_atomico,
        text="Selecione um elemento na tabela periódica",
        font=("Arial", 11),
        bg=PAINEL,
        fg=TEXTO
    )

    lbl_elemento_atomico.pack()

    # CRIAR GRÁFICO 3D
    figura = Figure(
        figsize=(7.0, 4.2),
        dpi=75,
        facecolor=PAINEL
    )

    figura.patch.set_facecolor(PAINEL)

    eixo_3d = figura.add_subplot(
        111,
        projection="3d"
    )

    # CONFIGURAÇÃO INICIAL: FUNDO ESCURO E SEM EIXOS
    eixo_3d.set_facecolor(PAINEL)
    eixo_3d.set_axis_off()

    eixo_3d.set_xticks([])
    eixo_3d.set_yticks([])
    eixo_3d.set_zticks([])

    eixo_3d.set_xlim(-4, 4)
    eixo_3d.set_ylim(-4, 4)
    eixo_3d.set_zlim(-4, 4)

    eixo_3d.set_box_aspect((1, 1, 1))

    figura.subplots_adjust(
        left=0,
        right=1,
        bottom=0,
        top=1
    )

    tela_grafico = FigureCanvasTkAgg(
        figura,
        master=quadro_atomico
    )

    widget_grafico = tela_grafico.get_tk_widget()

    # REMOVER FUNDO BRANCO DO WIDGET TKINTER
    widget_grafico.configure(
        bg=PAINEL,
        highlightthickness=0,
        borderwidth=0
    )

    widget_grafico.pack(
        side="left",
        padx=(0, 8),
        pady=2
    )

    # DESENHAR O GRÁFICO VAZIO JÁ COM FUNDO ESCURO
    tela_grafico.draw()

    # INFORMAÇÕES DAS PARTÍCULAS
    quadro_particulas = tk.Frame(
        quadro_atomico,
        bg=PAINEL
    )

    quadro_particulas.pack(
        side="left",
        fill="both",
        expand=True,
        padx=8
    )

    lbl_protons = tk.Label(
        quadro_particulas,
        text="Prótons: --",
        font=("Arial", 13, "bold"),
        bg=PAINEL,
        fg="#ff7777"
    )

    lbl_protons.pack(anchor="w", pady=7)

    lbl_neutrons = tk.Label(
        quadro_particulas,
        text="Nêutrons: --",
        font=("Arial", 13, "bold"),
        bg=PAINEL,
        fg="#cccccc"
    )

    lbl_neutrons.pack(anchor="w", pady=7)

    lbl_eletrons = tk.Label(
        quadro_particulas,
        text="Elétrons: --",
        font=("Arial", 13, "bold"),
        bg=PAINEL,
        fg="#75baff"
    )

    lbl_eletrons.pack(anchor="w", pady=7)

    tk.Label(
        quadro_particulas,
        text=(
            "MODELO DE BOHR\n\n"
            "Prótons: vermelho\n"
            "Nêutrons: cinza\n"
            "Elétrons: azul e outras cores\n"
            "Órbitas: cinza\n\n"
            "Representação didática.\n"
            "Não está em escala real."
        ),
        font=("Arial", 9),
        bg=PAINEL,
        fg=TEXTO,
        justify="left"
    ).pack(anchor="w", pady=(15, 0))

    # DISTRIBUIÇÃO DOS ELÉTRONS
    def obter_camadas_eletronicas(numero_atomico):

        subniveis = [
            (1, 2),
            (2, 2), (2, 6),
            (3, 2), (3, 6),
            (4, 2), (3, 10), (4, 6),
            (5, 2), (4, 10), (5, 6),
            (6, 2), (4, 14), (5, 10), (6, 6),
            (7, 2), (5, 14), (6, 10), (7, 6)
        ]

        camadas = [0] * 7
        restantes = numero_atomico

        for nivel, capacidade in subniveis:

            if restantes <= 0:
                break

            quantidade = min(restantes, capacidade)

            camadas[nivel - 1] += quantidade
            restantes -= quantidade

        return [
            quantidade
            for quantidade in camadas
            if quantidade > 0
        ]

    # ATUALIZAR MODELO ATÔMICO
    def atualizar_modelo_atomico(el):

        numero_atomico = int(el["atomic_number"])

        simbolo = el.get("symbol", "")
        nome_elemento = el.get("name", simbolo)

        massa_atomica = el.get("atomic_weight")

        if pd.notna(massa_atomica):
            numero_massa = int(round(float(massa_atomica)))
        else:
            numero_massa = numero_atomico

        quantidade_protons = numero_atomico
        quantidade_eletrons = numero_atomico

        quantidade_neutrons = max(
            0,
            numero_massa - numero_atomico
        )

        # ATUALIZAR INFORMAÇÕES
        lbl_elemento_atomico.config(
            text=f"{nome_elemento} ({simbolo})"
        )

        lbl_protons.config(
            text=f"Prótons: {quantidade_protons}"
        )

        lbl_neutrons.config(
            text=f"Nêutrons: {quantidade_neutrons}"
        )

        lbl_eletrons.config(
            text=f"Elétrons: {quantidade_eletrons}"
        )

        # LIMPAR GRÁFICO
        eixo_3d.clear()

        eixo_3d.set_facecolor(PAINEL)
        eixo_3d.set_axis_off()

        eixo_3d.set_xticks([])
        eixo_3d.set_yticks([])
        eixo_3d.set_zticks([])

        eixo_3d.set_xlim(-4, 4)
        eixo_3d.set_ylim(-4, 4)
        eixo_3d.set_zlim(-4, 4)

        eixo_3d.set_box_aspect((1, 1, 1))

        eixo_3d.view_init(
            elev=25,
            azim=35
        )

        # NÚCLEO ATÔMICO
        quantidade_nucleo = (
            quantidade_protons + quantidade_neutrons
        )

        pontos_nucleo = min(quantidade_nucleo, 50)

        coordenadas_x = []
        coordenadas_y = []
        coordenadas_z = []

        for indice in range(pontos_nucleo):

            altura = 1 - 2 * (indice + 0.5) / pontos_nucleo

            angulo = indice * 2.399963

            raio = math.sqrt(1 - altura ** 2) * 0.35

            coordenadas_x.append(
                raio * math.cos(angulo)
            )

            coordenadas_y.append(
                raio * math.sin(angulo)
            )

            coordenadas_z.append(
                altura * 0.35
            )

        quantidade_protons_desenhados = min(
            quantidade_protons,
            pontos_nucleo
        )

        # DESENHAR PRÓTONS
        if quantidade_protons_desenhados > 0:

            eixo_3d.scatter(
                coordenadas_x[:quantidade_protons_desenhados],
                coordenadas_y[:quantidade_protons_desenhados],
                coordenadas_z[:quantidade_protons_desenhados],
                color="#ff6666",
                s=28,
                depthshade=False
            )

        # DESENHAR NÊUTRONS
        if pontos_nucleo > quantidade_protons_desenhados:

            eixo_3d.scatter(
                coordenadas_x[quantidade_protons_desenhados:],
                coordenadas_y[quantidade_protons_desenhados:],
                coordenadas_z[quantidade_protons_desenhados:],
                color="#d9d9d9",
                s=28,
                depthshade=False
            )

        # CAMADAS ELETRÔNICAS
        distribuicao_camadas = obter_camadas_eletronicas(
            numero_atomico
        )

        cores_eletrons = [
            "#75baff",
            "#72dfb0",
            "#e8c56a",
            "#c49bff"
        ]

        angulos_orbita = [
            ponto * 2 * math.pi / 40
            for ponto in range(41)
        ]

        for indice_camada, quantidade_camada in enumerate(
            distribuicao_camadas
        ):

            raio_orbita = 0.9 + indice_camada * 0.55

            inclinacao = indice_camada * 0.45

            # DESENHAR ÓRBITA
            pontos_orbita_x = [
                raio_orbita * math.cos(angulo)
                for angulo in angulos_orbita
            ]

            pontos_orbita_y = [
                raio_orbita * math.sin(angulo)
                * math.cos(inclinacao)
                for angulo in angulos_orbita
            ]

            pontos_orbita_z = [
                raio_orbita * math.sin(angulo)
                * math.sin(inclinacao)
                for angulo in angulos_orbita
            ]

            eixo_3d.plot(
                pontos_orbita_x,
                pontos_orbita_y,
                pontos_orbita_z,
                color="#777777",
                linewidth=0.7,
                alpha=0.7
            )

            # POSIÇÕES DOS ELÉTRONS
            posicoes_x = []
            posicoes_y = []
            posicoes_z = []

            for indice_eletron in range(quantidade_camada):

                angulo = (
                    indice_eletron * 2 * math.pi
                    / quantidade_camada
                )

                posicoes_x.append(
                    raio_orbita * math.cos(angulo)
                )

                posicoes_y.append(
                    raio_orbita
                    * math.sin(angulo)
                    * math.cos(inclinacao)
                )

                posicoes_z.append(
                    raio_orbita
                    * math.sin(angulo)
                    * math.sin(inclinacao)
                )

            # DESENHAR TODOS OS ELÉTRONS DE UMA VEZ
            eixo_3d.scatter(
                posicoes_x,
                posicoes_y,
                posicoes_z,
                color=cores_eletrons[
                    indice_camada % len(cores_eletrons)
                ],
                s=35,
                depthshade=False
            )

        # ATUALIZAR GRÁFICO
        tela_grafico.draw_idle()

    return janela


if __name__ == "__main__":

    iniciar_gui_ex4().mainloop()
