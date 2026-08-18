from flask import Flask, render_template, request

app = Flask(__name__)


def validar_permissoes(nome, sobrenome, idade):
    idade = int(idade)
    nome_completo = f"{nome} {sobrenome}".strip()

    return {
        "nome_completo": nome_completo,
        "pode_votar": idade >= 16,
        "pode_dirigir": idade >= 18,
    }


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/validacao", methods=["GET", "POST"])
def validacao():
    resultado = None

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        sobrenome = request.form.get("sobrenome", "").strip()
        idade = request.form.get("idade", "0").strip()

        try:
            resultado = validar_permissoes(nome, sobrenome, idade)
        except ValueError:
            resultado = {
                "nome_completo": f"{nome} {sobrenome}".strip(),
                "pode_votar": False,
                "pode_dirigir": False,
            }

    return render_template("validacao.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)
