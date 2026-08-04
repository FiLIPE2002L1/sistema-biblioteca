import os
import oracledb
from dotenv import load_dotenv

load_dotenv()


def conectar():
    """
    Cria e retorna uma conexão com o banco Oracle.
    As credenciais vêm do arquivo .env (não sobe pro GitHub).
    """
    usuario = os.getenv("DB_USUARIO")
    senha = os.getenv("DB_SENHA")
    host = os.getenv("DB_HOST")
    porta = os.getenv("DB_PORTA")
    service_name = os.getenv("DB_SERVICE_NAME")

    dsn = oracledb.makedsn(host, porta, service_name=service_name)

    try:
        conexao = oracledb.connect(user=usuario, password=senha, dsn=dsn)
        print("Conexão com Oracle realizada com sucesso!")
        return conexao
    except oracledb.Error as e:
        print(f"Erro ao conectar ao banco: {e}")
        return None


if __name__ == "__main__":
    conexao = conectar()
    if conexao:
        print("Objeto de conexão:", conexao)
        conexao.close()