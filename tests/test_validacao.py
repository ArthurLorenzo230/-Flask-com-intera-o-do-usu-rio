from app import validar_permissoes


def test_maior_de_18_pode_votar_e_dirigir():
    resultado = validar_permissoes("Maria", "Silva", 25)

    assert resultado["nome_completo"] == "Maria Silva"
    assert resultado["pode_votar"] is True
    assert resultado["pode_dirigir"] is True


def test_de_16_a_17_pode_votar_nao_dirigir():
    resultado = validar_permissoes("Joao", "Pereira", 17)

    assert resultado["pode_votar"] is True
    assert resultado["pode_dirigir"] is False


def test_menor_16_nao_pode_votar_nem_dirigir():
    resultado = validar_permissoes("Ana", "Costa", 15)

    assert resultado["pode_votar"] is False
    assert resultado["pode_dirigir"] is False
