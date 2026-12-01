import tkinter as tk

# Dicionário que define o fluxo da decisão
fluxo = {
    "inicio": {
        "pergunta": "Qual é o objetivo principal do projeto?",
        "opcoes": [
            ("Criar um site ou sistema web", "web"),
            ("Analisar dados ou Inteligência Artificial", "dados"),
            ("Criar um programa para computador (Desktop)", "desktop")
        ]
    },
    "web": {
        "pergunta": "Prefere algo rápido de montar ou um sistema complexo?",
        "opcoes": [
            ("Rápido e simples", "res_flask"),
            ("Completo e robusto", "res_django")
        ]
    },
    "dados": {
        "pergunta": "O foco é visualização simples ou modelos avançados?",
        "opcoes": [
            ("Painéis visuais interativos", "res_streamlit"),
            ("Machine Learning profundo", "res_pytorch")
        ]
    },
    "desktop": {
        "pergunta": "Quer algo nativo sem instalar nada ou visual moderno?",
        "opcoes": [
            ("Nativo e leve", "res_tkinter"),
            ("Visual moderno e bonito", "res_customtkinter")
        ]
    },
    # Resultados finais
    "res_flask": {"resultado": "Recomendação: Use Flask ou FastAPI."},
    "res_django": {"resultado": "Recomendação: Use Django."},
    "res_streamlit": {"resultado": "Recomendação: Use Streamlit."},
    "res_pytorch": {"resultado": "Recomendação: Use Scikit-Learn ou PyTorch."},
    "res_tkinter": {"resultado": "Recomendação: Use Tkinter (como este exemplo!)."},
    "res_customtkinter": {"resultado": "Recomendação: Use CustomTkinter ou PyQt."}
}

class AppDecisao:
    def __init__(self, root):
        self.root = root
        self.root.title("Assistente de Decisão")
        
        # Ativa o modo Fullscreen (Tela Cheia)
        self.root.attributes('-fullscreen', True)
        
        # Permite sair do programa pressionando a tecla ESC
        self.root.bind("<Escape>", lambda event: self.root.destroy())

        # Frame principal para centralizar o conteúdo no meio do monitor
        self.container = tk.Frame(root)
        self.container.place(relx=0.5, rely=0.5, anchor="center")

        self.label = tk.Label(
            self.container, 
            text="", 
            font=("Arial", 22, "bold"), 
            wraplength=800, 
            pady=30
        )
        self.label.pack()

        self.frame_botoes = tk.Frame(self.container)
        self.frame_botoes.pack(pady=10)

        # Botão discreto no canto inferior para fechar o programa
        btn_sair = tk.Button(
            root, 
            text="Sair (ESC)", 
            font=("Arial", 10), 
            fg="red",
            command=self.root.destroy
        )
        btn_sair.place(relx=0.98, rely=0.96, anchor="se")

        self.carregar_etapa("inicio")

    def carregar_etapa(self, chave):
        for widget in self.frame_botoes.winfo_children():
            widget.destroy()

        etapa = fluxo[chave]

        if "resultado" in etapa:
            self.label.config(text=etapa["resultado"], fg="green")
            btn_reiniciar = tk.Button(
                self.frame_botoes, 
                text="Recomeçar", 
                font=("Arial", 14),
                width=25, 
                pady=10,
                command=lambda: self.carregar_etapa("inicio")
            )
            btn_reiniciar.pack(pady=10)
            return

        self.label.config(text=etapa["pergunta"], fg="black")
        for texto_botao, proxima_chave in etapa["opcoes"]:
            btn = tk.Button(
                self.frame_botoes, 
                text=texto_botao, 
                font=("Arial", 14),
                width=40, 
                pady=10,
                command=lambda pk=proxima_chave: self.carregar_etapa(pk)
            )
            btn.pack(pady=8)

if __name__ == "__main__":
    janela = tk.Tk()
    app = AppDecisao(janela)
    janela.mainloop()
