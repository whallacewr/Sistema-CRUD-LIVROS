
import tkinter as tk
from tkinter import ttk
from dados import livros


def abrir_tela_listagem(janela):
    tela_listagem = tk.Toplevel(janela)
    tela_listagem.title("Lista de Livros")
    tela_listagem.geometry("1000x550")
    tela_listagem.configure(bg="#F2F4F8")

    titulo = tk.Label(
        tela_listagem,
        text="LIVROS CADASTRADOS NO ACERVO",
        font=("Arial", 18, "bold"),
        fg="#18314D",
        bg="#F2F4F8"
    )
    titulo.pack(pady=20)

    colunas = (
        "codigo",
        "titulo",
        "autor",
        "genero",
        "preco",
        "quantidade"
    )

    tabela = ttk.Treeview(
        tela_listagem,
        columns=colunas,
        show="headings"
    )

    tabela.heading("codigo", text="Código")
    tabela.heading("titulo", text="Título")
    tabela.heading("autor", text="Autor")
    tabela.heading("genero", text="Gênero")
    tabela.heading("preco", text="Preço")
    tabela.heading("quantidade", text="Quantidade")

    tabela.column("codigo", width=70, anchor="center")
    tabela.column("titulo", width=220)
    tabela.column("autor", width=180)
    tabela.column("genero", width=120, anchor="center")
    tabela.column("preco", width=100, anchor="center")
    tabela.column("quantidade", width=100, anchor="center")

    tabela.pack(fill="both", expand=True, padx=20, pady=10)

    if not livros:
        tabela.insert(
            "",
            "end",
            values=("", "Nenhum livro cadastrado", "", "", "", "")
        )
    else:
        for livro in livros:
            tabela.insert(
                "",
                "end",
                values=(
                    livro["codigo"],
                    livro["titulo"],
                    livro["autor"],
                    livro["genero"],
                    f"R$ {livro['preco']:.2f}",
                    livro["quantidade"]
                )
            )
