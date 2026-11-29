import pytest
from alvo import iscube


# R1 — Retorna True se o inteiro for o cubo de algum inteiro; caso contrário, False.

@pytest.mark.parametrize("valor", [1, -1, 0, 64, 8, 27, -8, -27, 1000, -1000])
def test_r1_cubos_perfeitos_retornam_true(valor):
    # Exemplos da docstring: iscube(1), iscube(-1), iscube(64), iscube(0)
    assert iscube(valor) is True


@pytest.mark.parametrize("valor", [2, 180, 3, 7, 10, 63, 65, -2, -180])
def test_r1_nao_cubos_retornam_false(valor):
    # Exemplos da docstring: iscube(2), iscube(180)
    assert iscube(valor) is False


def test_r1_exemplo_da_docstring_um():
    assert iscube(1) is True


def test_r1_exemplo_da_docstring_dois():
    assert iscube(2) is False


def test_r1_exemplo_da_docstring_menos_um():
    assert iscube(-1) is True


def test_r1_exemplo_da_docstring_sessenta_e_quatro():
    assert iscube(64) is True


def test_r1_exemplo_da_docstring_zero():
    assert iscube(0) is True


def test_r1_exemplo_da_docstring_cento_e_oitenta():
    assert iscube(180) is False


# R1 — Valores-limite em torno de cubos (fronteiras entre cubos consecutivos)

@pytest.mark.parametrize("valor", [7, 9, 26, 28, -7, -9, -26, -28])
def test_r1_valores_vizinhos_de_cubos_retornam_false(valor):
    # Valores imediatamente abaixo/acima de cubos perfeitos não são cubos
    assert iscube(valor) is False


@pytest.mark.parametrize("n", [-5, -2, 2, 5, 10])
def test_r1_cubo_de_inteiro_qualquer_retorna_true(n):
    # Para qualquer inteiro n, n**3 é cubo de inteiro
    assert iscube(n ** 3) is True
