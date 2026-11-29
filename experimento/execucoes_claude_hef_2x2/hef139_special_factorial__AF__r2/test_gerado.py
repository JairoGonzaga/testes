import pytest
from alvo import special_factorial


# R1 — brazilian_factorial(n) = n! * (n-1)! * ... * 1!, para n > 0

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Único termo: 1! = 1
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


def test_r1_resultado_segue_produto_dos_fatoriais_para_n6():
    # 6! * 5! * 4! * 3! * 2! * 1! = 720 * 120 * 24 * 6 * 2 * 1 = 24883200
    assert special_factorial(6) == 24883200


def test_r1_fronteira_inferior_n1_e_o_menor_valor_valido():
    # n = 1 é o limite inferior permitido (n > 0)
    assert special_factorial(1) == 1


def test_r1_crescimento_monotono_para_n_crescente():
    # Cada incremento de n multiplica o resultado por (n)! adicional e não diminui
    valores = [special_factorial(n) for n in range(1, 7)]
    assert all(a < b for a, b in zip(valores, valores[1:]))
