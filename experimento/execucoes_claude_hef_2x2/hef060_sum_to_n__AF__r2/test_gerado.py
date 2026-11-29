import pytest

from alvo import sum_to_n


# R1 — sum_to_n soma os números de 1 até n (inclusive).

def test_r1_exemplo_n_30():
    # Exemplo da docstring
    assert sum_to_n(30) == 465


def test_r1_exemplo_n_100():
    # Exemplo da docstring
    assert sum_to_n(100) == 5050


def test_r1_exemplo_n_5():
    # Exemplo da docstring
    assert sum_to_n(5) == 15


def test_r1_exemplo_n_10():
    # Exemplo da docstring
    assert sum_to_n(10) == 55


def test_r1_exemplo_n_1():
    # Exemplo da docstring; valor-limite inferior do intervalo 1..n
    assert sum_to_n(1) == 1


@pytest.mark.parametrize("n, esperado", [
    (2, 3),      # 1 + 2
    (3, 6),      # 1 + 2 + 3
    (4, 10),     # 1 + 2 + 3 + 4
    (20, 210),   # soma de 1 a 20
])
def test_r1_soma_sequencial(n, esperado):
    # Verifica a soma de 1 até n para valores adicionais
    assert sum_to_n(n) == esperado
