from livros import inserir_livro, listar_livros, atualizar_livro, excluir_livro
from usuarios import inserir_usuario, listar_usuarios, atualizar_usuario, excluir_usuario
from emprestimos import emprestar_livro, devolver_livro, listar_emprestimos


def menu():
    while True:
        print("\n===== SISTEMA DE BIBLIOTECA =====")
        print("1. Cadastrar livro")
        print("2. Listar livros")
        print("3. Cadastrar usuário")
        print("4. Listar usuários")
        print("5. Emprestar livro")
        print("6. Devolver livro")
        print("7. Listar empréstimos")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            try:
                quantidade = int(input("Quantidade: "))
            except ValueError:
                print("Quantidade inválida! Digite um número.")
                continue
            inserir_livro(titulo, autor, quantidade)

        elif opcao == "2":
            listar_livros()

        elif opcao == "3":
            nome = input("Nome: ")
            email = input("Email: ")
            inserir_usuario(nome, email)

        elif opcao == "4":
            listar_usuarios()

        elif opcao == "5":
            try:
                id_usuario = int(input("ID do usuário: "))
                id_livro = int(input("ID do livro: "))
            except ValueError:
                print("ID inválido! Digite um número.")
                continue
            emprestar_livro(id_usuario, id_livro)

        elif opcao == "6":
            try:
                id_emprestimo = int(input("ID do empréstimo: "))
            except ValueError:
                print("ID inválido! Digite um número.")
                continue
            devolver_livro(id_emprestimo)

        elif opcao == "7":
            listar_emprestimos()

        elif opcao == "0":
            print("Saindo... até mais!")
            break

        else:
            print("Opção inválida, tenta de novo.")


if __name__ == "__main__":
    menu()