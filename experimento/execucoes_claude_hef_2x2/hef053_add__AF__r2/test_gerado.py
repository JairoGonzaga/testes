import pytest
from alvo import add


# R1 — Somar dois números x e y (exemplos da docstring)

def test_r1_exemplo_docstring_2_3():
    # R1: add(2, 3) deve retornar 5
    assert add(2, 3) == 5


def test_r1_exemplo_docstring_5_7():
    # R1: add(5, 7) deve retornar 12
    assert add(5, 7) == 12


def test_r1_soma_inteiros_positivos():
    # R1: soma de dois inteiros positivos
    assert add(10, 20) == 30


def test_r1_soma_com_zero():
    # R1: somar zero não altera o outro operando
    assert add(0, 0) == 0
    assert add(0, 7) == 7
    assert add(7, 0) == 7


def test_r1_soma_com_negativos():
    # R1: soma envolvendo números negativos
    assert add(-2, -3) == -5
    assert add(-5, 3) == -2
    assert add(5, -3) == 2


def test_r1_soma_comutativa():
    # R1: a ordem dos operandos não altera o resultado
    assert add(4, 9) == add(9, 4)


def test_r1_soma_resultado_zero_com_opostos():
    # R1: números opostos somam zero
    assert add(6, -6) == 0


def test_r1_valores_grandes():
    # R1: soma de valores grandes (fronteira de magnitude)
    grande = 10**18
    assert add(grande, grande) == 2 * grande
