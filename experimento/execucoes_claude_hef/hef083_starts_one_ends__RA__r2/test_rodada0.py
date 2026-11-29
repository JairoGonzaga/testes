import pytest
from alvo import starts_one_ends


# R1 — Para n == 1, retorna 1 (único inteiro de 1 dígito positivo que começa ou termina com 1).
def test_r1_n_igual_a_1_retorna_1():
    assert starts_one_ends(1) == 1


# R1 — Para n >= 2, retorna 18 * 10**(n-2).
def test_r1_n_igual_a_2_retorna_18():
    assert starts_one_ends(2) == 18


def test_r1_n_igual_a_3_retorna_180():
    assert starts_one_ends(3) == 180


def test_r1_n_igual_a_4_retorna_1800():
    assert starts_one_ends(4) == 1800


def test_r1_n_igual_a_5_retorna_18000():
    assert starts_one_ends(5) == 18000


def test_r1_n_igual_a_10_retorna_18_vezes_10_elevado_a_8():
    assert starts_one_ends(10) == 18 * 10**8


# R1 — Valores-limite do ramo "n == 1" (um lado: exatamente 1; outro lado: 2 é o primeiro do ramo else).
def test_r1_limite_inferior_do_ramo_else_n_igual_a_2():
    assert starts_one_ends(2) == 18 * 10**0


def test_r1_limite_logo_abaixo_de_1_zero():
    # Entrada fora do domínio (inteiro positivo). O código atual não levanta erro:
    # cai no ramo else com 10**(-2) -> fração. Fixa o comportamento atual.
    assert starts_one_ends(0) == pytest.approx(18 * 10 ** (0 - 2))


def test_r1_negativo_segue_formula_do_ramo_else():
    # Fixa o comportamento atual para entrada negativa (não tratada pelo código).
    assert starts_one_ends(-1) == pytest.approx(18 * 10 ** (-1 - 2))


def test_r1_n_igual_a_1_nao_usa_formula_do_ramo_else():
    # Garante que o ramo especial (retorno 1) prevalece sobre a fórmula (que daria 18/10**-1 = 180).
    assert starts_one_ends(1) != 18 * 10 ** (1 - 2)
    assert starts_one_ends(1) == 1


# R1 — Tipo de retorno para entradas inteiras válidas.
@pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
def test_r1_retorno_para_inteiros_validos_eh_int(n):
    assert isinstance(starts_one_ends(n), int)
