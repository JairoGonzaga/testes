import pytest
from alvo import fib4


# R1 — Casos base definidos na docstring
def test_r1_caso_base_n0():
    assert fib4(0) == 0


def test_r1_caso_base_n1():
    assert fib4(1) == 0


def test_r1_caso_base_n2():
    assert fib4(2) == 2


def test_r1_caso_base_n3():
    assert fib4(3) == 0


# R1 — Exemplos da docstring
def test_r1_exemplo_docstring_n5():
    assert fib4(5) == 4


def test_r1_exemplo_docstring_n6():
    assert fib4(6) == 8


def test_r1_exemplo_docstring_n7():
    assert fib4(7) == 14


# R1 — Relação de recorrência: fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)
@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia(n):
    esperado = fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)
    assert fib4(n) == esperado


# R1 — Valores de referência calculados a partir da recorrência definida
def test_r1_valores_sequencia_inicial():
    sequencia_esperada = [0, 0, 2, 0, 4, 8, 14, 26, 48, 88, 162]
    for n, valor in enumerate(sequencia_esperada):
        assert fib4(n) == valor


# R1 — Entradas inválidas: a especificação não define comportamento para
# n negativo nem para tipos não inteiros, portanto não há asserções sobre isso.
