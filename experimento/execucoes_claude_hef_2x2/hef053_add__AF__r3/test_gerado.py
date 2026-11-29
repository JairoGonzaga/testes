import pytest

from alvo import add


# R1 — Somar dois números x e y (exemplos da docstring)

def test_r1_soma_exemplo_2_3_resulta_5():
    assert add(2, 3) == 5


def test_r1_soma_exemplo_5_7_resulta_12():
    assert add(5, 7) == 12


def test_r1_soma_com_zero_a_esquerda():
    assert add(0, 4) == 4


def test_r1_soma_com_zero_a_direita():
    assert add(4, 0) == 4


def test_r1_soma_de_dois_zeros():
    assert add(0, 0) == 0


def test_r1_soma_com_negativos():
    assert add(-3, -4) == -7


def test_r1_soma_positivo_com_negativo():
    assert add(10, -4) == 6


def test_r1_soma_negativo_com_positivo_resultado_negativo():
    assert add(-10, 4) == -6


def test_r1_soma_resulta_em_zero_com_opostos():
    assert add(7, -7) == 0


def test_r1_soma_e_comutativa():
    assert add(3, 9) == add(9, 3)


def test_r1_soma_numeros_grandes():
    assert add(10**12, 10**12) == 2 * 10**12
