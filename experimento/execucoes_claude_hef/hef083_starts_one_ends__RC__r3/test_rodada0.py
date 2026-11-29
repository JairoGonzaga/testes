import pytest
from alvo import starts_one_ends


# R1 — Para n == 1 o resultado é 1 (único inteiro de 1 dígito que começa e termina com 1).
def test_r1_n1_retorna_1():
    assert starts_one_ends(1) == 1


# R1 — Para n >= 2 o resultado é 18 * 10**(n-2).
def test_r1_n2_retorna_18():
    assert starts_one_ends(2) == 18


def test_r1_n3_retorna_180():
    assert starts_one_ends(3) == 180


def test_r1_n4_retorna_1800():
    assert starts_one_ends(4) == 1800


def test_r1_n5_retorna_18000():
    assert starts_one_ends(5) == 18000


def test_r1_n10_retorna_18_vezes_10_elevado_a_8():
    assert starts_one_ends(10) == 18 * 10**8


# Valores-limite na fronteira do if (n == 1 vs n >= 2)
def test_r1_limite_inferior_n0_cai_no_ramo_geral():
    # Entrada fora do domínio (inteiro positivo). O código atual não levanta
    # erro: aplica a fórmula geral, 18 * 10**(-2) = 0.18.
    assert starts_one_ends(0) == pytest.approx(0.18)


def test_r1_fronteira_n1_e_n2_sao_distintos():
    # Garante que o ramo especial de n == 1 não coincide com o ramo geral.
    assert starts_one_ends(1) != 18 * 10**(1 - 2) or starts_one_ends(1) == 1
    assert starts_one_ends(1) == 1
    assert starts_one_ends(2) == 18


# Entradas inválidas: negativos e não inteiros passam pela fórmula geral sem erro.
def test_r1_entrada_negativa_n_menos1_aplica_formula_geral():
    assert starts_one_ends(-1) == pytest.approx(18 * 10**(-3))


def test_r1_entrada_float_inteira_n2_0_aplica_formula_geral():
    # Comportamento atual: float aceito e calculado pela fórmula geral.
    assert starts_one_ends(2.0) == pytest.approx(18.0)


def test_r1_entrada_float_n1_0_retorna_1_pelo_ramo_especial():
    # 1.0 == 1 é verdadeiro em Python, logo cai no ramo especial.
    assert starts_one_ends(1.0) == 1
