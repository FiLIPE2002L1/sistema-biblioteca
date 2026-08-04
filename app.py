from flask import Flask, render_template, request, redirect, url_for, flash

from livros import inserir_livro, listar_livros, excluir_livro
from usuarios import inserir_usuario, listar_usuarios, excluir_usuario
from emprestimos import emprestar_livro, devolver_livro, listar_emprestimos

app = Flask(__name__)
app.secret_key = "troque-esta-chave-por-algo-seguro"


@app.route("/")
def index():
    return render_template("index.html")


# ---------- LIVROS ----------
@app.route("/livros", methods=["GET", "POST"])
def livros():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        autor = request.form.get("autor")
        try:
            quantidade = int(request.form.get("quantidade"))
        except (TypeError, ValueError):
            flash("Quantidade inválida.", "erro")
            return redirect(url_for("livros"))
        inserir_livro(titulo, autor, quantidade)
        flash("Livro cadastrado com sucesso!", "sucesso")
        return redirect(url_for("livros"))

    lista = listar_livros() or []
    return render_template("livros.html", livros=lista)


@app.route("/livros/excluir/<int:id_livro>", methods=["POST"])
def excluir_livro_route(id_livro):
    excluir_livro(id_livro)
    flash("Livro excluído.", "sucesso")
    return redirect(url_for("livros"))


# ---------- USUARIOS ----------
@app.route("/usuarios", methods=["GET", "POST"])
def usuarios():
    if request.method == "POST":
        nome = request.form.get("nome")
        email = request.form.get("email")
        inserir_usuario(nome, email)
        flash("Usuário cadastrado com sucesso!", "sucesso")
        return redirect(url_for("usuarios"))

    lista = listar_usuarios() or []
    return render_template("usuarios.html", usuarios=lista)


@app.route("/usuarios/excluir/<int:id_usuario>", methods=["POST"])
def excluir_usuario_route(id_usuario):
    excluir_usuario(id_usuario)
    flash("Usuário excluído.", "sucesso")
    return redirect(url_for("usuarios"))


# ---------- EMPRESTIMOS ----------
@app.route("/emprestimos", methods=["GET", "POST"])
def emprestimos():
    if request.method == "POST":
        try:
            id_usuario = int(request.form.get("id_usuario"))
            id_livro = int(request.form.get("id_livro"))
        except (TypeError, ValueError):
            flash("Selecione um usuário e um livro válidos.", "erro")
            return redirect(url_for("emprestimos"))
        emprestar_livro(id_usuario, id_livro)
        flash("Empréstimo registrado!", "sucesso")
        return redirect(url_for("emprestimos"))

    lista_emprestimos = listar_emprestimos() or []
    lista_livros = listar_livros() or []
    lista_usuarios = listar_usuarios() or []
    return render_template(
        "emprestimos.html",
        emprestimos=lista_emprestimos,
        livros=lista_livros,
        usuarios=lista_usuarios,
    )


@app.route("/emprestimos/devolver/<int:id_emprestimo>", methods=["POST"])
def devolver_route(id_emprestimo):
    devolver_livro(id_emprestimo)
    flash("Devolução registrada!", "sucesso")
    return redirect(url_for("emprestimos"))


if __name__ == "__main__":
    app.run(debug=True)