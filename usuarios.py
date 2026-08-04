import oracledb
from conexoes_02 import conectar


def inserir_usuario(nome, email):
    """Insere um novo usuário usando a sequence seq_usuarios para gerar o ID."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            INSERT INTO usuario_teste (id_usuario, nome, email)
            VALUES (seq_usuarios.NEXTVAL, :1, :2)
            """,
            (nome, email)
        )
        conexao.commit()
        print(f"Usuário '{nome}' inserido com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao inserir usuário: {e}")
    finally:
        cursor.close()
        conexao.close()


def listar_usuarios():
    """Lista todos os usuários cadastrados."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id_usuario, nome, email FROM usuario_teste ORDER BY id_usuario")
        usuarios = cursor.fetchall()

        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            print("\n--- USUÁRIOS CADASTRADOS ---")
            for usuario in usuarios:
                print(f"ID: {usuario[0]} | Nome: {usuario[1]} | Email: {usuario[2]}")
        return usuarios
    except oracledb.Error as e:
        print(f"Erro ao listar usuários: {e}")
    finally:
        cursor.close()
        conexao.close()


def atualizar_usuario(id_usuario, nome=None, email=None):
    """Atualiza os dados de um usuário pelo ID. Só altera os campos informados."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute(
            """
            UPDATE usuario_teste
            SET nome = COALESCE(:1, nome),
                email = COALESCE(:2, email)
            WHERE id_usuario = :3
            """,
            (nome, email, id_usuario)
        )
        conexao.commit()
        if cursor.rowcount == 0:
            print(f"Nenhum usuário encontrado com ID {id_usuario}.")
        else:
            print(f"Usuário ID {id_usuario} atualizado com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao atualizar usuário: {e}")
    finally:
        cursor.close()
        conexao.close()


def excluir_usuario(id_usuario):
    """Remove um usuário pelo ID."""
    conexao = conectar()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM usuario_teste WHERE id_usuario = :1", (id_usuario,))
        conexao.commit()
        if cursor.rowcount == 0:
            print(f"Nenhum usuário encontrado com ID {id_usuario}.")
        else:
            print(f"Usuário ID {id_usuario} excluído com sucesso!")
    except oracledb.Error as e:
        print(f"Erro ao excluir usuário: {e}")
    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    inserir_usuario("Maria Silva", "maria.silva@email.com")
    inserir_usuario("João Pereira", "joao.pereira@email.com")
    listar_usuarios()