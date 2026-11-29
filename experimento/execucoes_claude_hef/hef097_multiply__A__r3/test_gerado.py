import pytest
from alvo import multiply


# R1 — Retorna o produto dos algarismos das unidades dos dois inteiros.

def test_r1_exemplo_148_412_retorna_16():
    # unidades: 8 e 2 -> 8 * 2 = 16
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    # unidades: 9 e 8 -> 9 * 8 = 72
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    # unidades: 0 e 1 -> 0 * 1 = 0
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_negativo15_retorna_20():
    # unidades: 4 e 5 (de -15, usa-se o algarismo das unidades) -> 4 * 5 = 20
    assert multiply(14, -15) == 20


def test_r1_ambos_negativos_usa_algarismo_das_unidades():
    # unidades: 4 e 5 -> 20
    assert multiply(-14, -15) == 20


def test_r1_unidade_zero_resulta_em_zero():
    # unidades: 0 e 7 -> 0
    assert multiply(10, 7) == 0


def test_r1_zero_com_zero_retorna_zero():
    assert multiply(0, 0) == 0


def test_r1_um_digito_cada_retorna_produto_direto():
    # unidades: 3 e 4 -> 12
    assert multiply(3, 4) == 12


def test_r1_numeros_de_um_algarismo_com_unidade_nove():
    # unidades: 9 e 9 -> 81
    assert multiply(9, 9) == 81


def test_r1_valor_maximo_de_unidade_multiplicado():
    # unidades: 9 e 9 -> 81, independentemente das dezenas
    assert multiply(999, 1999) == 81
