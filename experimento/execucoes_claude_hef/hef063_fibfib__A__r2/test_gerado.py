import pytest

from alvo import fibfib


# R1 — Valores base definidos pela especificação


def test_r1_fibfib_0_retorna_0():
    assert fibfib(0) == 0


def test_r1_fibfib_1_retorna_0():
    assert fibfib(1) == 0


def test_r1_fibfib_2_retorna_1():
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


# R1 — Exemplos fornecidos na docstring


def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 — Verificação da recorrência para uma faixa de valores


@pytest.mark.parametrize("n", range(3, 20))
def test_r1_recorrencia_para_faixa(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)
