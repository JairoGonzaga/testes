import pytest
from alvo import add


# R1 — Soma de dois números (exemplos da docstring)

def test_r1_exemplo_2_mais_3():
    assert add(2, 3) == 5


def test_r1_exemplo_5_mais_7():
    assert add(5, 7) == 12


def test_r1_soma_com_zero():
    assert add(0, 0) == 0
    assert add(10, 0) == 10
    assert add(0, 10) == 10


def test_r1_soma_com_negativos():
    assert add(-2, -3) == -5
    assert add(-2, 3) == 1
    assert add(2, -3) == -1


def test_r1_soma_e_comutativa():
    assert add(4, 9) == add(9, 4)


def test_r1_soma_com_valores_grandes():
    assert add(10**12, 10**12) == 2 * 10**12
