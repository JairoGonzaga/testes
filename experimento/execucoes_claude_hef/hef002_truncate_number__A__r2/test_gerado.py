import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal de um número positivo de ponto flutuante
# (o maior inteiro menor que o número é a parte inteira; o restante é a parte decimal, sempre < 1).

def test_r1_exemplo_da_docstring_3_5_retorna_0_5():
    assert truncate_number(3.5) == pytest.approx(0.5)


def test_r1_parte_decimal_menor_que_1():
    assert truncate_number(3.5) < 1


def test_r1_parte_decimal_nao_negativa_para_positivos():
    assert truncate_number(7.25) >= 0


def test_r1_numero_com_parte_decimal_pequena():
    assert truncate_number(10.125) == pytest.approx(0.125)


def test_r1_numero_com_muitas_casas_decimais():
    assert truncate_number(2.123456) == pytest.approx(0.123456)


def test_r1_inteiro_positivo_representado_como_float_retorna_zero():
    assert truncate_number(5.0) == pytest.approx(0.0)


def test_r1_valor_proximo_de_1_retorna_quase_1_mas_menor_que_1():
    result = truncate_number(4.999)
    assert result == pytest.approx(0.999)
    assert result < 1


def test_r1_numero_pequeno_menor_que_1_retorna_ele_mesmo():
    # Para 0 <= x < 1, a parte inteira é 0 e a parte decimal é o próprio número.
    assert truncate_number(0.75) == pytest.approx(0.75)


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == pytest.approx(0.0)


def test_r1_resultado_e_float():
    assert isinstance(truncate_number(3.5), float)


def test_r1_resultado_mais_parte_inteira_reconstroi_o_numero():
    # Propriedade: número = parte inteira + parte decimal.
    x = 12.375
    decimal = truncate_number(x)
    assert math.floor(x) + decimal == pytest.approx(x)
