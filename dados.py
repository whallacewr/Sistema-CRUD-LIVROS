from arquivo import carregar_livros

livros = carregar_livros()

isbns_cadastrados = {
    livro["isbn"] for livro in livros
}
