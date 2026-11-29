import pytest
from alvo import fib4


# R1 — Casos base definidos na docstring
def test_r1_caso_base_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_caso_base_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_caso_base_n3_retorna_0():
    assert fib4(3) == 0


# R1 — Exemplos de uso da docstring
def test_r1_exemplo_fib4_5_retorna_4():
    assert fib4(5) == 4


def test_r1_exemplo_fib4_6_retorna_8():
    assert fib4(6) == 8


def test_r1_exemplo_fib4_7_retorna_14():
    assert fib4(7) == 14


# R1 — Recorrência fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4) para n >= 4
@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia_para_n_maior_ou_igual_a_4(n):
    assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)


# R1 — Valores calculados a partir da recorrência a partir dos casos base
@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 2),
        (5, 4),
        (6, 8),
        (7, 14),
        (8, 26),
        (9, 48),
        (10, 88),
    ],
)
def test_r1_sequencia_calculada_pela_recorrencia(n, esperado):
    assert fib4(n) == esperado
