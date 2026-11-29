import pytest

from alvo import fib


# R1 — Comportamento descrito na docstring: retorna o n-ésimo número de Fibonacci.
# Exemplos da docstring: fib(10) == 55, fib(1) == 1, fib(8) == 21.

def test_r1_exemplo_docstring_fib_10():
    assert fib(10) == 55


def test_r1_exemplo_docstring_fib_1():
    assert fib(1) == 1


def test_r1_exemplo_docstring_fib_8():
    assert fib(8) == 21


def test_r1_sequencia_inicial_de_fibonacci():
    # Sequência de Fibonacci a partir de n = 1: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55
    esperado = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    for n, valor in enumerate(esperado, start=1):
        assert fib(n) == valor, f"fib({n}) deveria ser {valor}"


def test_r1_fronteira_n_igual_a_2():
    # Segundo termo da sequência de Fibonacci (1, 1, ...).
    assert fib(2) == 1


def test_r1_recorrencia_fibonacci():
    # Propriedade da definição: fib(n) = fib(n-1) + fib(n-2) para n >= 3.
    for n in range(3, 20):
        assert fib(n) == fib(n - 1) + fib(n - 2), f"recorrência falhou em n={n}"


def test_r1_valor_grande_fib_30():
    assert fib(30) == 832040
