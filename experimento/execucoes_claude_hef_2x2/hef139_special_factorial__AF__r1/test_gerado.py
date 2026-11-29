import pytest
from alvo import special_factorial


# R1 — brazilian_factorial(n) = n! * (n-1)! * ... * 1!, para n > 0

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Caso-limite inferior válido: 1! = 1
    assert special_factorial(1) == 1


def test_r1_n2_retorna_2():
    # 2! * 1! = 2 * 1 = 2
    assert special_factorial(2) == 2


def test_r1_n3_retorna_12():
    # 3! * 2! * 1! = 6 * 2 * 1 = 12
    assert special_factorial(3) == 12


def test_r1_n5_retorna_34560():
    # 5! * 4! * 3! * 2! * 1! = 120 * 24 * 6 * 2 * 1 = 34560
    assert special_factorial(5) == 34560


def test_r1_resultado_e_inteiro():
    assert isinstance(special_factorial(4), int)


def test_r1_crescimento_monotono_para_n_crescente():
    valores = [special_factorial(n) for n in range(1, 7)]
    assert all(a < b for a, b in zip(valores, valores[1:]))
