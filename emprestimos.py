import oracledb
from conexoes_02 import conectar


def emprestar_livro(id_usuario, id_livro):
    """Registra um novo empréstimo, se houver quantidade disponível do livro."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()

        # Verifica se o livro existe e tem quantidade disponível
        cursor.execute("SELECT quantidade FROM livros WHERE id_livro = :1", (id_livro,))
        resultado = cursor.fetchone()

        if resultado is None:
            print(f"Livro ID {id_livro} não encontrado.")
            return

        if resultado[0] <= 0:
            print(f"Livro ID {id_livro} sem exemplares disponíveis no momento.")
            return

        # Insere o empréstimo
        cursor.execute(
            """
            INSERT INTO emprestimos (id_emprestimo, id_usuario, id_livro, data_emprestimo, status)
            VALUES (seq_emprestimos.NEXTVAL, :1, :2, SYSDATE, 'EMPRESTADO')
            """,
            (id_usuario, id_livro)
        )

        # Diminui a quantidade disponível do livro
        cursor.execute(
            "UPDATE livros SET quantidade = quantidade - 1 WHERE id_livro = :1",
            (id_livro,)
        )

        conexao.commit()
        print(f"Empréstimo registrado com sucesso! (Usuário {id_usuario} -> Livro {id_livro})")
    except oracledb.Error as e:
        print(f"Erro ao registrar empréstimo: {e}")
        conexao.rollback()
    finally:
        cursor.close()
        conexao.close()


def devolver_livro(id_emprestimo):
    """Marca um empréstimo como devolvido e devolve a quantidade ao estoque do livro."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()

        # Busca o empréstimo pra saber qual livro devolver e confirmar que está em aberto
        cursor.execute(
            "SELECT id_livro, status FROM emprestimos WHERE id_emprestimo = :1",
            (id_emprestimo,)
        )
        resultado = cursor.fetchone()

        if resultado is None:
            print(f"Empréstimo ID {id_emprestimo} não encontrado.")
            return

        id_livro, status = resultado
        if status == 'DEVOLVIDO':
            print(f"Empréstimo ID {id_emprestimo} já foi devolvido anteriormente.")
            return

        # Atualiza o empréstimo
        cursor.execute(
            """
            UPDATE emprestimos
            SET data_devolucao = SYSDATE, status = 'DEVOLVIDO'
            WHERE id_emprestimo = :1
            """,
            (id_emprestimo,)
        )

        # Devolve a quantidade ao estoque
        cursor.execute(
            "UPDATE livros SET quantidade = quantidade + 1 WHERE id_livro = :1",
            (id_livro,)
        )

        conexao.commit()
        print(f"Devolução registrada com sucesso! (Empréstimo {id_emprestimo})")
    except oracledb.Error as e:
        print(f"Erro ao registrar devolução: {e}")
        conexao.rollback()
    finally:
        cursor.close()
        conexao.close()


def listar_emprestimos():
    """Lista todos os empréstimos, com nome do usuário e título do livro."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            SELECT e.id_emprestimo, u.nome, l.titulo, e.data_emprestimo, e.data_devolucao, e.status
            FROM emprestimos e
            JOIN usuario_teste u ON e.id_usuario = u.id_usuario
            JOIN livros l ON e.id_livro = l.id_livro
            ORDER BY e.id_emprestimo
            """
        )
        emprestimos = cursor.fetchall()

        if not emprestimos:
            print("Nenhum empréstimo registrado.")
        else:
            print("\n--- EMPRÉSTIMOS ---")
            for emp in emprestimos:
                data_dev = emp[4].strftime("%d/%m/%Y") if emp[4] else "Em aberto"
                print(f"ID: {emp[0]} | Usuário: {emp[1]} | Livro: {emp[2]} | "
                      f"Emprestado em: {emp[3].strftime('%d/%m/%Y')} | Devolução: {data_dev} | Status: {emp[5]}")
        return emprestimos
    except oracledb.Error as e:
        print(f"Erro ao listar empréstimos: {e}")
    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    emprestar_livro(1, 1)   # Maria pega emprestado "Dom Casmurro"
    listar_emprestimos()