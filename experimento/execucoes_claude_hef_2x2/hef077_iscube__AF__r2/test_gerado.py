import pytest
from alvo import iscube


# R1 — Retorna True se o inteiro for o cubo de algum inteiro; caso contrário, False.

@pytest.mark.parametrize("a", [1, -1, 8, -8, 27, 64, -64, 1000, -1000])
def test_r1_cubos_perfeitos_retornam_true(a):
    assert iscube(a) is True


def test_r1_exemplo_docstring_1_retorna_true():
    assert iscube(1) is True


def test_r1_exemplo_docstring_2_retorna_false():
    assert iscube(2) is False


def test_r1_exemplo_docstring_negativo_menos_um_retorna_true():
    assert iscube(-1) is True


def test_r1_exemplo_docstring_64_retorna_true():
    assert iscube(64) is True


def test_r1_exemplo_docstring_zero_retorna_true():
    assert iscube(0) is True


def test_r1_exemplo_docstring_180_retorna_false():
    assert iscube(180) is False


@pytest.mark.parametrize("a", [2, 3, 5, 6, 7, 9, 26, 28, 63, 65, 180, -2, -9, -63])
def test_r1_nao_cubos_retornam_false(a):
    assert iscube(a) is False


@pytest.mark.parametrize("a", [0, 1, -1])
def test_r1_fronteira_zero_e_unitarios_retornam_true(a):
    assert iscube(a) is True


@pytest.mark.parametrize("a", [7, 8, 9, -7, -8, -9])
def test_r1_fronteira_vizinhos_do_cubo_8(a):
    expected = a in (8, -8)
    assert iscube(a) is expected
