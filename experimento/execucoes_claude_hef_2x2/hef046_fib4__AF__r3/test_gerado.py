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


# R1 — Exemplos de uso da docstring
def test_r1_exemplo_docstring_n5():
    assert fib4(5) == 4


def test_r1_exemplo_docstring_n6():
    assert fib4(6) == 8


def test_r1_exemplo_docstring_n7():
    assert fib4(7) == 14


# R1 — Recorrência fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4) para n >= 4
@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia_quatro_termos(n):
    assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)


# R1 — Valor da sequência em n = 4 derivado diretamente da recorrência
# fib4(4) = fib4(3) + fib4(2) + fib4(1) + fib4(0) = 0 + 2 + 0 + 0 = 2
def test_r1_fronteira_primeiro_termo_recursivo():
    assert fib4(4) == 2


# R1 — Sequência completa dos primeiros termos
def test_r1_sequencia_inicial_completa():
    esperado = [0, 0, 2, 0, 2, 4, 8, 14]
    assert [fib4(i) for i in range(len(esperado))] == esperado
