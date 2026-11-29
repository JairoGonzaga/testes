import pytest

from alvo import sum_to_n


# R1 — sum_to_n soma os números de 1 até n (exemplos da docstring)

def test_r1_exemplo_n_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_n_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_n_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_n_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_n_1():
    assert sum_to_n(1) == 1


# R1 — valores-limite da faixa descrita (1 até n)

def test_r1_limite_inferior_soma_de_1_a_2():
    # 1 + 2 = 3
    assert sum_to_n(2) == 3


def test_r1_limite_inferior_soma_de_1_a_3():
    # 1 + 2 + 3 = 6
    assert sum_to_n(3) == 6


def test_r1_soma_de_1_a_50():
    # Fórmula n*(n+1)/2 = 50*51/2 = 1275
    assert sum_to_n(50) == 1275


def test_r1_soma_de_1_a_1000():
    assert sum_to_n(1000) == 500500


# R1 — relação entre valores consecutivos: sum_to_n(n) - sum_to_n(n-1) == n

@pytest.mark.parametrize("n", [2, 5, 10, 25, 99])
def test_r1_incremento_consecutivo_igual_a_n(n):
    assert sum_to_n(n) - sum_to_n(n - 1) == n
