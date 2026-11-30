from crud import (
    cadastrar_livro,
    listar_livros,
    buscar_livro,
    editar_livro,
    excluir_livro,
    vender_livro,
    relatorio_estoque,
    relatorio_genero,
    relatorio_valor_total_acervo
)

def main():
    while True:
        print("\n==== SISTEMA DE GERENCIAMENTO DE LIVROS =====")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Buscar livro")
        print("4 - Editar livro")
        print("5 - Excluir livro")
        print("6 - Vender livro")
        print("7 - Relatório de estoque")
        print("8 - Relatório por gênero")
        print("9 - Valor total do acervo")
        print("0 - Sair")


        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()

        elif opcao == "2":
            listar_livros()

        elif opcao == "3":
            buscar_livro()

        elif opcao == "4":
            editar_livro()

        elif opcao == "5":
            excluir_livro()

        elif opcao == "6":
            vender_livro()

        elif opcao == "7":
            relatorio_estoque()

        elif opcao == "8":
            relatorio_genero()

        elif opcao == "9":
            relatorio_valor_total_acervo()

        elif opcao == "0":
            print("Sistema encerrado.!")
            break

        else:
            print("Opcão inválida.")

if __name__ == "__main__":
 main()
