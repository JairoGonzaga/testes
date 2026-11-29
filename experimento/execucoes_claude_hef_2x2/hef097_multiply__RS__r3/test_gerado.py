"""Testes de regressão para multiply(a, b).

Fixam o comportamento atual: retorna o produto dos dígitos das unidades
de a e b, usando abs(a % 10) * abs(b % 10).
"""
import pytest

from alvo import multiply


# R1 — Exemplos da docstring

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_menos15_retorna_20():
    assert multiply(14, -15) == 20


# R1 — Caminhos e valores-limite do módulo 10 (unidade)

def test_r1_unidade_zero_em_a_resulta_zero():
    assert multiply(0, 7) == 0


def test_r1_unidade_zero_em_b_resulta_zero():
    assert multiply(7, 0) == 0


def test_r1_ambos_zero_resulta_zero():
    assert multiply(0, 0) == 0


def test_r1_unidade_nove_no_limite_superior():
    assert multiply(9, 9) == 81


def test_r1_dezena_exata_unidade_zero_no_limite():
    # 10 % 10 == 0, fronteira entre unidade 9 e unidade 0
    assert multiply(10, 9) == 0


def test_r1_dezena_mais_um_unidade_um():
    # 11 % 10 == 1, primeiro valor após a fronteira
    assert multiply(11, 1) == 1


def test_r1_nove_mais_dez_mantem_unidade_nove():
    assert multiply(19, 19) == 81


def test_r1_unidade_um_multiplicado_por_um():
    assert multiply(1, 1) == 1


def test_r1_unidade_dois_com_cinco():
    assert multiply(2, 5) == 10


def test_r1_unidade_cinco_com_cinco():
    assert multiply(5, 5) == 25


# R1 — Sinais negativos (abs aplicado após o módulo)

def test_r1_ambos_negativos_resulta_positivo():
    assert multiply(-3, -4) == 12


def test_r1_a_negativo_b_positivo():
    assert multiply(-3, 4) == 12


def test_r1_a_positivo_b_negativo():
    assert multiply(3, -4) == 12


def test_r1_negativo_com_unidade_zero_resulta_zero():
    assert multiply(-20, 7) == 0


def test_r1_negativo_com_dezena_mantem_unidade():
    # -12 % 10 == 8 em Python; abs(8) == 8
    assert multiply(-12, 3) == 24


def test_r1_negativo_unidade_nove():
    # -19 % 10 == 1; abs(1) == 1
    assert multiply(-19, 1) == 1


def test_r1_menos_um_com_menos_um():
    # -1 % 10 == 9
    assert multiply(-1, -1) == 81


def test_r1_menos_dez_com_nove():
    # -10 % 10 == 0
    assert multiply(-10, 9) == 0


# R1 — Entradas grandes e valores de unidade a partir de dezenas/centenas

def test_r1_entrada_grande_usa_somente_unidade():
    assert multiply(123456789, 987654321) == 9 * 1


def test_r1_centenas_com_unidades_distintas():
    assert multiply(100, 999) == 0


def test_r1_centena_mais_unidade_dois_com_quatro():
    assert multiply(102, 304) == 8


# R1 — Entradas válidas de tipos inteiros especiais (assumido válido)

def test_r1_bool_true_tratado_como_inteiro_um():
    # True % 10 == 1 e abs(1) == 1
    assert multiply(True, 5) == 5


def test_r1_bool_false_tratado_como_inteiro_zero():
    assert multiply(False, 5) == 0


# R1 — Ordem de argumentos é comutativa no resultado

@pytest.mark.parametrize("a, b", [(148, 412), (19, 28), (14, -15), (-3, 7)])
def test_r1_comutatividade(a, b):
    assert multiply(a, b) == multiply(b, a)


# R1 — Entradas inválidas (a especificação assume entrada válida; o
# comportamento atual para tipos não inteiros é fixado como lançamento
# de exceção, pois o operador % não é suportado para esses tipos)

def test_r1_entrada_invalida_string_lanca_typeerror():
    with pytest.raises(TypeError):
        multiply("12", 3)


def test_r1_entrada_invalida_none_lanca_typeerror():
    with pytest.raises(TypeError):
        multiply(None, 3)


def test_r1_entrada_invalida_float_retorna_resultado_com_unidade_inteira():
    # float % 10 é suportado pelo Python; fixa o comportamento atual
    assert multiply(12.0, 3.0) == 6.0
