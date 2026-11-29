"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção) de sum_to_n(n),
que soma os inteiros de 1 a n. Qualquer mudança futura que altere
esse comportamento deve fazer algum destes testes falhar.
"""

import pytest

from alvo import sum_to_n


# ---------------------------------------------------------------------------
# R1 — Soma dos inteiros de 1 a n (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_n_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_n_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_n_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_n_1():
    assert sum_to_n(1) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho de limite inferior: n = 0 (range(1) é vazio após +1 -> soma 0)
# O código usa sum(range(n + 1)); para n = 0 o range é range(0, 1) = [0].
# ---------------------------------------------------------------------------

def test_r1_limite_n_zero_retorna_zero():
    assert sum_to_n(0) == 0


# ---------------------------------------------------------------------------
# R1 — Valores pequenos consecutivos (fixam a fórmula em todo o intervalo inicial)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (2, 3),
        (3, 6),
        (4, 10),
        (6, 21),
        (7, 28),
        (8, 36),
        (9, 45),
    ],
)
def test_r1_valores_pequenos_consecutivos(n, esperado):
    assert sum_to_n(n) == esperado


# ---------------------------------------------------------------------------
# R1 — Valores maiores, fixando a fórmula n(n+1)/2 em outras magnitudes
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (50, 1275),
        (99, 4950),
        (101, 5151),
        (1000, 500500),
    ],
)
def test_r1_valores_maiores(n, esperado):
    assert sum_to_n(n) == esperado


# ---------------------------------------------------------------------------
# R1 — Retorno é um inteiro (tipo do resultado do sum sobre range)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    resultado = sum_to_n(10)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_r1_retorno_para_zero_e_inteiro():
    resultado = sum_to_n(0)
    assert isinstance(resultado, int)


# ---------------------------------------------------------------------------
# R1 — Entradas negativas: range(n + 1) com n < -1 é vazio, sum() devolve 0
# O código atual não trata negativos explicitamente; fixa-se o retorno atual.
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [-1, -2, -10, -100])
def test_r1_entrada_negativa_retorna_zero(n):
    assert sum_to_n(n) == 0


def test_r1_limite_menos_um_retorna_zero():
    # n = -1 -> range(0) é vazio -> soma 0 (limite entre negativo e zero)
    assert sum_to_n(-1) == 0


def test_r1_limite_menos_dois_retorna_zero():
    # n = -2 -> range(-1) é vazio -> soma 0
    assert sum_to_n(-2) == 0


# ---------------------------------------------------------------------------
# R1 — Fronteira entre limite inferior e primeiro valor positivo
# ---------------------------------------------------------------------------

def test_r1_fronteira_zero_para_um():
    assert sum_to_n(0) == 0
    assert sum_to_n(1) == 1


def test_r1_fronteira_um_para_dois():
    assert sum_to_n(1) == 1
    assert sum_to_n(2) == 3


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras: o código atual usa range(n + 1), que levanta
# TypeError para float e str. Fixa-se a exceção atual.
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(5.0)


def test_r1_entrada_float_fracionaria_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(5.5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n("10")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(None)


# ---------------------------------------------------------------------------
# R1 — Booleano é subclasse de int em Python: True + 1 = 2, range(2) -> soma 1
# ---------------------------------------------------------------------------

def test_r1_entrada_true_equivale_a_um():
    assert sum_to_n(True) == 1


def test_r1_entrada_false_equivale_a_zero():
    assert sum_to_n(False) == 0
