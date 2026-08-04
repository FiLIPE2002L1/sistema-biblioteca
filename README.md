# 📚 Sistema de Biblioteca

Sistema completo de gerenciamento de biblioteca, desenvolvido em Python com banco de dados Oracle e interface web em Flask. Permite cadastrar livros, usuários, e controlar empréstimos e devoluções de forma simples e organizada.

## 🚀 Tecnologias utilizadas

- **Python 3.14**
- **Oracle Database** (via biblioteca `oracledb`)
- **Flask** (interface web)
- **HTML/CSS** (templates com Jinja2)

## 📂 Estrutura do projeto

    Biblioteca_python/
    ├── conexoes_02.py       # Conexão com o banco Oracle
    ├── livros.py             # CRUD de livros
    ├── usuarios.py            # CRUD de usuários
    ├── emprestimos.py          # Lógica de empréstimo e devolução
    ├── main.py               # Interface via terminal (menu de texto)
    ├── app.py                # Interface web (Flask)
    ├── templates/              # Páginas HTML da interface web
    │   ├── base.html
    │   ├── index.html
    │   ├── livros.html
    │   ├── usuarios.html
    │   └── emprestimos.html
    ├── .gitignore
    └── README.md

## 🗄️ Banco de dados

O sistema utiliza três tabelas principais no Oracle:

| Tabela | Descrição |
|---|---|
| `livros` | Armazena título, autor e quantidade disponível |
| `usuario_teste` | Armazena nome e email dos usuários |
| `emprestimos` | Lidir -Forcega usuários a livros, com data de empréstimo, devolução e status |

As tabelas usam `PRIMARY KEY`, `FOREIGN KEY` e `CHECK CONSTRAINT` para garantir a integridade dos dados, e três `SEQUENCE`s (`seq_livros`, `seq_usuarios`, `seq_emprestimos`) para gerar os IDs automaticamente a cada novo registro.

## ⚙️ Como rodar o projeto

### 1. Pré-requisitos
- Python 3.10 ou superior instalado
- Oracle Database instalado e rodando (local ou remoto)
- Tabelas e sequences criadas no banco (ver script SQL na seção abaixo)

### 2. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/sistema-biblioteca.git
cd sistema-biblioteca
```

### 3. Criar e ativar o ambiente virtual

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install oracledb flask
```

### 5. Configurar a conexão com o banco

Edite o arquivo `conexoes_02.py` com o usuário, senha, host e service_name do seu Oracle:

```python
usuario = "seu_usuario"
senha = "sua_senha"
host = "localhost"
porta = 1521
service_name = "XEPDB1"
```

### 6. Rodar o sistema

**Opção A — Interface web (recomendada):**

```bash
python app.py
```

Depois acesse `http://127.0.0.1:5000` no navegador.

**Opção B — Interface via terminal:**

```bash
python main.py
```

## 🗃️ Script de criação das tabelas

```sql
CREATE TABLE livros (
    id_livro   NUMBER,
    titulo     VARCHAR2(4000),
    autor      VARCHAR2(4000),
    quantidade NUMBER
);

CREATE TABLE usuario_teste (
    id_usuario NUMBER,
    nome       VARCHAR2(150),
    email      VARCHAR2(4000)
);

CREATE TABLE emprestimos (
    id_emprestimo   NUMBER,
    id_usuario      NUMBER,
    id_livro        NUMBER,
    data_emprestimo DATE,
    data_devolucao  DATE,
    status          VARCHAR2(4000)
);

ALTER TABLE livros ADD CONSTRAINT pk_livros PRIMARY KEY (id_livro);
ALTER TABLE usuario_teste ADD CONSTRAINT pk_usuario_teste PRIMARY KEY (id_usuario);
ALTER TABLE emprestimos ADD CONSTRAINT pk_emprestimos PRIMARY KEY (id_emprestimo);

ALTER TABLE emprestimos ADD CONSTRAINT fk_emp_usuario FOREIGN KEY (id_usuario) REFERENCES usuario_teste (id_usuario);
ALTER TABLE emprestimos ADD CONSTRAINT fk_emp_livro FOREIGN KEY (id_livro) REFERENCES livros (id_livro);

CREATE SEQUENCE seq_livros START WITH 1 INCREMENT BY 1;
CREATE SEQUENCE seq_usuarios START WITH 1 INCREMENT BY 1;
CREATE SEQUENCE seq_emprestimos START WITH 1 INCREMENT BY 1;
```

## ✅ Funcionalidades

- [x] Cadastro, listagem e exclusão de livros
- [x] Cadastro, listagem e exclusão de usuários
- [x] Registro de empréstimos, com verificação de estoque disponível
- [x] Registro de devoluções, com atualização automática do estoque
- [x] Interface web com formulários (Flask)
- [x] Interface alternativa via terminal

## 🔜 Próximos passos

- Melhorar a interface visual
- Controle de estoque mais detalhado
- Validações adicionais nos formulários
- Autenticação de usuários

## 👤 Autor

Desenvolvido por [seu nome aqui] como projeto de estudo de Python, Oracle e Flask.