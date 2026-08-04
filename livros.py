import oracledb
from conexoes_02 import conectar

def inserir_livro(titulo, autor, quantidade):
    """Insere um novo livro usando a sequence seq_livros pra gerar um id."""
    conexao = conectar()
    if not conectar:
        return

    try:

        cursor = conexao.cursor()
        cursor.execute(
            """
            INSERT INTO livros (id_livro, titulo, autor, quantidade)
            VALUES (seq_livros.nextval, :1, :2, :3)
            """,
            (titulo, autor, quantidade)
        )
        conexao.commit()
        print(f"Livro '{titulo}' inserido com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao inserir livro: {e}")    
    finally:
        cursor.close()
        conexao.close()

def listar_livros():
    """Lista todos os livros cadastrados."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id_livro, titulo, autor, quantidade FROM livros ORDER BY 1")
        livros = cursor.fetchall()

        if not livros:
            print("Nenhum livro cadastrado.")
        else:
            print("\n----Livros cadastrados ---")
            for livro in livros:
                print(f"ID: {livro[0]} | Título: {livro[1]} Autor: {livro[2]} | Qtd: {livro[3]}")
        return livros
    except oracledb.Error as e:
        print(f"Erro ao listar livros: {e}")
    finally:
        cursor.close()
        conexao.close()

def atualizar_livro(id_livro, titulo=None, autor=None, quantidade=None):
    """Atualiza os dados de um livro pelo ID. Só altera os campos informados."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            UPDATE livros
            SET titulo = COALESCE(:1, titulo),
                autor = COALESCE(:2, autor),
                quantidade = COALESCE(:3, quantidade)
            WHERE id_livro = :4
            """,
            (titulo, autor, quantidade, id_livro)    
        )
        conexao.commit()
        if cursor.rowcount == 0:
            print(f"Nenhum livro encontrado com ID {id_livro}.")
        else:
            print(f"Livro ID {id_livro} atualizado com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao atualizar livro: {e}")
    finally:
        cursor.close()
        conexao.close()

def excluir_livro(id_livro):
    """Remove um livro pelo ID"""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute("DELE FROM livros 'WHERE id_livro = :1", (id_livro,))
        conexao.commit()
        if cursor.rowcount == 0:
            print(f"Nenhum livro encontrado com ID {id_livro}.")
        else:
            print(f"Livro ID {id_livro} excluido com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao excluir livro: {e}")
    finally:
        cursor.close()
        conexao.close()

if __name__ == "__main__":
    inserir_livro("Dom Casmurro", "Machado de assis", 5)
    inserir_livro("1984", "George Orwell", 3)
    listar_livros()