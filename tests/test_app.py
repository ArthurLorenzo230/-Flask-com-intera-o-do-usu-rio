from app import app


def test_rota_validacao_processa_formulario():
    client = app.test_client()

    resposta = client.post(
        "/validacao",
        data={
            "nome": "Carlos",
            "sobrenome": "Mendes",
            "idade": "20",
        },
        follow_redirects=True,
    )

    assert resposta.status_code == 200
    assert b"Carlos Mendes" in resposta.data
    assert b"Pode votar: Sim" in resposta.data
    assert b"Pode dirigir: Sim" in resposta.data
