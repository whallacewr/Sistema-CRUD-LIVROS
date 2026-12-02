import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from crud import cadastrar_dados_livros
from tela_listagem import abrir_tela_listagem


def abrir_tela_cadastro():
    tela_cadastro = tk.Toplevel(janela)
    tela_cadastro.title("Cadastrar Livro")
    tela_cadastro.geometry("600x850")
    tela_cadastro.configure(bg="#F2F4F8")

    titulo_cadastro = tk.Label(
        tela_cadastro,
        text="CADASTRAR NOVO LIVRO",
        font=("Arial", 18, "bold"),
        fg="#18314D",
        bg="#F2F4F8",
    )

    titulo_cadastro.pack(pady=20)

    label_titulo = tk.Label(
        tela_cadastro, text="Título do Livro:", font=("Arial", 12), bg="#F2F4F8"
    )

    label_titulo.pack(pady=(10, 5))

    entrada_titulo = tk.Entry(tela_cadastro, font=("Arial", 12), width=35)

    entrada_titulo.pack()

    label_autor = tk.Label(
        tela_cadastro, text="Autor do Livro:", font=("Arial", 12), bg="#F2F4F8"
    )

    label_autor.pack(pady=(10, 5))

    entrada_autor = tk.Entry(tela_cadastro, font=("Arial", 12), width=35)

    entrada_autor.pack()

    label_isbn = tk.Label(
        tela_cadastro, text="ISBN do Livro:", font=("Arial", 12), bg="#F2F4F8"
    )

    label_isbn.pack(pady=(10, 5))

    entrada_isbn = tk.Entry(tela_cadastro, font=("Arial", 12), width=35)

    entrada_isbn.pack()

    label_genero = tk.Label(
        tela_cadastro, text="Gênero do Livro:", font=("Arial", 12), bg="#F2F4F8"
    )

    label_genero.pack(pady=(10, 5))

    entrada_genero = ttk.Combobox(
        tela_cadastro, font=("Arial", 12), width=33, state="readonly"
    )

    entrada_genero["values"] = (
        "Romance",
        "Ficção",
        "Cordel",
        "Poesia",
        "Didático",
        "Infantil",
        "Biografia",
        "Outros",
    )

    entrada_genero.pack()

    label_estado = tk.Label(
        tela_cadastro, text="Estado de Conservação:", font=("Arial", 12), bg="#F2F4F8"
    )

    label_estado.pack(pady=(10, 5))

    entrada_estado = ttk.Combobox(
        tela_cadastro, font=("Arial", 12), width=33, state="readonly"
    )

    entrada_estado["values"] = ("Ótimo", "Bom", "Regular")

    entrada_estado.pack()

    label_preco = tk.Label(
        tela_cadastro,
        text="Preço do Livro (R$):",
        font=("Arial", 12),
        bg="#F2F4F8"
    )

    label_preco.pack(pady=(10, 5))

    entrada_preco = tk.Entry(
       tela_cadastro,
       font=("Arial", 12),
       width=35
    )

    entrada_preco.pack()

    label_quantidade = tk.Label(
        tela_cadastro,
        text="Quantidade de Livros:",
        font=("Arial", 12),
        bg="#F2F4F8"
    )

    label_quantidade.pack(pady=(10, 5))

    entrada_quantidade = tk.Entry(
        tela_cadastro,
        font=("Arial", 12),
        width=35
    )

    entrada_quantidade.pack()

    def salvar_livro():
        titulo = entrada_titulo.get()
        autor = entrada_autor.get()
        isbn = entrada_isbn.get()
        genero = entrada_genero.get()
        estado = entrada_estado.get()
        preco = entrada_preco.get()
        quantidade = entrada_quantidade.get()

        sucesso, mensagem = cadastrar_dados_livros(
            titulo, autor, isbn, genero, estado, preco, quantidade
        )

        if sucesso:
            messagebox.showinfo("Sucesso", mensagem)

            entrada_titulo.delete(0, tk.END)
            entrada_autor.delete(0, tk.END)
            entrada_isbn.delete(0, tk.END)
            entrada_genero.set("")
            entrada_estado.set("")
            entrada_preco.delete(0, tk.END)
            entrada_quantidade.delete(0, tk.END)
        else:
            messagebox.showerror("Erro no cadastro", mensagem)

    botao_salvar = tk.Button(
        tela_cadastro,
        text="Salvar Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
        command=salvar_livro
    )

    botao_salvar.pack(pady=20)


janela = tk.Tk()

janela.title("Sebo Encontro dos Rios")
janela.geometry("800x550")
janela.configure(bg="#F2F4F8")

titulo = tk.Label(
        janela,
        text="SEBO ENCONTRO DOS RIOS",
        font=("Arial", 24, "bold"),
        fg="#18314D",
        bg="#F2F4F8",
)

titulo.pack(pady=30)

subtitulo = tk.Label(
        janela,
        text="Sistema de Gerenciamento de Livros",
        font=("Arial", 13),
        fg="#64748B",
        bg="#F2F4F8",
)

subtitulo.pack(pady=(0, 25))

frame_botoes = tk.Frame(janela, bg="#F2F4F8")

frame_botoes.pack(pady=10)

botao_listar = tk.Button(
        frame_botoes,
        text="Listar Livros",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
        command=lambda: abrir_tela_listagem(janela))

botao_listar.grid(row=0, column=1, padx=10, pady=10)

botao_cadastrar = tk.Button(
        frame_botoes,
        text="Cadastrar Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
        command=abrir_tela_cadastro,
    )

botao_cadastrar.grid(row=0, column=0, padx=10, pady=10)

botao_buscar = tk.Button(
        frame_botoes,
        text="Buscar Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
    )

botao_buscar.grid(row=1, column=0, padx=10, pady=10)

botao_editar = tk.Button(
        frame_botoes,
        text="Editar Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
    )

botao_editar.grid(row=1, column=1, padx=10, pady=10)

botao_vender = tk.Button(
        frame_botoes,
        text="Vender Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
    )

botao_vender.grid(row=2, column=0, padx=10, pady=10)

botao_excluir = tk.Button(
        frame_botoes,
        text="Excluir Livro",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
    )

botao_excluir.grid(row=2, column=1, padx=10, pady=10)

botao_relatorios = tk.Button(
        frame_botoes,
        text="Relatórios",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
    )

botao_relatorios.grid(row=3, column=0, padx=10, pady=10)

botao_sair = tk.Button(
        frame_botoes,
        text="Sair",
        font=("Arial", 12, "bold"),
        bg="#18314D",
        fg="white",
        width=22,
        height=2,
        cursor="hand2",
        command=janela.destroy,
    )

botao_sair.grid(row=3, column=1, padx=10, pady=10)


janela.mainloop()
