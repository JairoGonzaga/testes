import pytest

from alvo import fib


# R1 — Comportamento descrito na docstring: n-ésimo número de Fibonacci.
# Exemplos da docstring: fib(10) == 55, fib(1) == 1, fib(8) == 21.


def test_r1_exemplo_docstring_fib_10():
    assert fib(10) == 55


def test_r1_exemplo_docstring_fib_1():
    assert fib(1) == 1


def test_r1_exemplo_docstring_fib_8():
    assert fib(8) == 21


@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (8, 21),
        (9, 34),
        (10, 55),
        (11, 89),
        (12, 144),
    ],
)
def test_r1_sequencia_fibonacci(n, esperado):
    assert fib(n) == esperado
