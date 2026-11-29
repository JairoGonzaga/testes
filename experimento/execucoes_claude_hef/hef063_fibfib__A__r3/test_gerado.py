import pytest

from alvo import fibfib


# R1 — Casos base da sequência
def test_r1_caso_base_n0():
    assert fibfib(0) == 0


def test_r1_caso_base_n1():
    assert fibfib(1) == 0


def test_r1_caso_base_n2():
    assert fibfib(2) == 1


# R1 — Relação de recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
def test_r1_recorrencia_n3():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0 = 1
    assert fibfib(3) == fibfib(2) + fibfib(1) + fibfib(0)
    assert fibfib(3) == 1


def test_r1_recorrencia_n4():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0 = 2
    assert fibfib(4) == fibfib(3) + fibfib(2) + fibfib(1)
    assert fibfib(4) == 2


def test_r1_recorrencia_n5_exemplo_docstring():
    # Exemplo explícito da docstring
    assert fibfib(5) == 4


def test_r1_recorrencia_n6():
    assert fibfib(6) == fibfib(5) + fibfib(4) + fibfib(3)
    assert fibfib(6) == 7


def test_r1_recorrencia_n8_exemplo_docstring():
    # Exemplo explícito da docstring
    assert fibfib(8) == 24


@pytest.mark.parametrize("n", [3, 4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia_para_varios_valores(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)
