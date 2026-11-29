import pytest

from alvo import fib


# R1 - Exemplos da docstring: fib(10) == 55, fib(1) == 1, fib(8) == 21
def test_r1_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_fib_8_retorna_21():
    assert fib(8) == 21


# R1 - Sequencia de Fibonacci: a partir do primeiro termo (n=1), os valores sao 1, 1, 2, 3, 5, ...
# (fib(1) == 1 e fib(8) == 21 indicam que a numeracao segue esse padrao)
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
    ],
)
def test_r1_sequencia_fibonacci_primeiros_termos(n, esperado):
    assert fib(n) == esperado


# R1 - Relacao de recorrencia: fib(n) == fib(n-1) + fib(n-2) para n >= 3
@pytest.mark.parametrize("n", [3, 4, 5, 6, 7, 8, 9, 10])
def test_r1_recorrencia_soma_dois_anteriores(n):
    assert fib(n) == fib(n - 1) + fib(n - 2)
