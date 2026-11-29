"""Testes de regressão para starts_one_ends.

Fixam o comportamento atual do código em produção:
- n == 1 -> 1
- n >= 2 -> 18 * 10**(n - 2)
"""
import pytest

from alvo import starts_one_ends


# R1 — Contagem de inteiros de n dígitos positivos que começam ou terminam com 1.

def test_r1_n_igual_a_1_retorna_1():
    # Caminho do if (n == 1): valor-limite inferior.
    assert starts_one_ends(1) == 1


def test_r1_n_igual_a_2_retorna_18():
    # Primeiro valor após o limite: caminho do return geral com expoente 0.
    assert starts_one_ends(2) == 18


def test_r1_n_igual_a_3_retorna_180():
    assert starts_one_ends(3) == 180


def test_r1_n_igual_a_4_retorna_1800():
    assert starts_one_ends(4) == 1800


def test_r1_n_igual_a_5_retorna_18000():
    assert starts_one_ends(5) == 18000


def test_r1_n_igual_a_10_retorna_18_vezes_10_elevado_a_8():
    assert starts_one_ends(10) == 18 * 10**8


def test_r1_n_grande_retorna_formula_exata():
    # Valor grande: inteiro de precisão arbitrária do Python.
    assert starts_one_ends(50) == 18 * 10**48


def test_r1_fronteira_entre_if_e_return_geral():
    # Compara os dois lados da condição n == 1: n=0 e n=2.
    # n=0 não pertence ao domínio, mas o código devolve 18 * 10**(-2) (float).
    assert starts_one_ends(2) == 18
    assert starts_one_ends(2) != 1


def test_r1_n_igual_a_0_comportamento_atual():
    # Entrada fora do domínio (inteiros positivos). O código atual não valida
    # e devolve o valor da fórmula com expoente -2, que é float.
    assert starts_one_ends(0) == pytest.approx(0.18)


def test_r1_n_negativo_comportamento_atual():
    # Entrada fora do domínio. Fixa a saída atual da fórmula com expoente negativo.
    assert starts_one_ends(-1) == pytest.approx(18 * 10 ** (-3))


def test_r1_tipo_de_retorno_para_n_1_e_int():
    assert isinstance(starts_one_ends(1), int)


def test_r1_tipo_de_retorno_para_n_maior_que_1_e_int():
    assert isinstance(starts_one_ends(2), int)
    assert isinstance(starts_one_ends(7), int)
