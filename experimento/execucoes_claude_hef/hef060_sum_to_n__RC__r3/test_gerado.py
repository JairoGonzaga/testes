"""Testes de regressão para sum_to_n (HumanEval/60 - HumanEvalFix)."""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_1():
    assert sum_to_n(1) == 1


# R1 — Caminhos e valores-limite da implementação sum(range(n + 1))

def test_r1_limite_zero_retorna_zero():
    # range(1) = [0]; soma = 0
    assert sum_to_n(0) == 0


def test_r1_limite_dois():
    assert sum_to_n(2) == 3


def test_r1_limite_tres():
    assert sum_to_n(3) == 6


def test_r1_limite_n_grande():
    assert sum_to_n(1000) == 500500


def test_r1_resultado_e_inteiro():
    assert isinstance(sum_to_n(10), int)


# R1 — Entradas negativas: range(n + 1) é vazio para n < 0, logo soma = 0

def test_r1_negativo_menos_um_retorna_zero():
    assert sum_to_n(-1) == 0


def test_r1_negativo_grande_retorna_zero():
    assert sum_to_n(-100) == 0


@pytest.mark.parametrize("n", [-1, -2, -10, -1000])
def test_r1_negativos_retornam_zero(n):
    assert sum_to_n(n) == 0


# R1 — Fronteira entre valores positivos e negativos

def test_r1_fronteira_zero_e_um_positivo():
    assert sum_to_n(0) == 0
    assert sum_to_n(1) == 1


def test_r1_fronteira_menos_um_e_zero():
    assert sum_to_n(-1) == 0
    assert sum_to_n(0) == 0


# R1 — Parametrizado com valores conhecidos (fórmula n*(n+1)/2)

@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 1),
        (2, 3),
        (3, 6),
        (4, 10),
        (5, 15),
        (10, 55),
        (30, 465),
        (100, 5050),
    ],
)
def test_r1_parametrizado_valores_conhecidos(n, esperado):
    assert sum_to_n(n) == esperado
