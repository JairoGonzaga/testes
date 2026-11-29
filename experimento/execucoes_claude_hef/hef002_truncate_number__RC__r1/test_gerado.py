import math

import pytest

from alvo import truncate_number


# R1: retorna a parte decimal de um número (number % 1.0)

def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_inteiro_positivo_sem_parte_decimal_retorna_zero():
    assert truncate_number(3.0) == 0.0


def test_r1_parte_decimal_menor_que_um_e_preservada():
    assert truncate_number(0.25) == 0.25


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_numero_menor_que_um_retorna_o_proprio_valor():
    assert truncate_number(0.75) == 0.75


def test_r1_inteiro_grande_sem_parte_decimal_retorna_zero():
    assert truncate_number(1_000_000.0) == 0.0


def test_r1_parte_decimal_de_numero_grande():
    assert truncate_number(123456.789) == pytest.approx(0.789, abs=1e-9)


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for valor in [0.1, 1.9, 2.999, 10.5, 99.01]:
        resultado = truncate_number(valor)
        assert 0.0 <= resultado < 1.0


def test_r1_retorna_float():
    assert isinstance(truncate_number(3.5), float)


def test_r1_inteiro_como_int_retorna_float_zero():
    resultado = truncate_number(4)
    assert resultado == 0.0
    assert isinstance(resultado, float)


def test_r1_inteiro_como_int_nao_zero_retorna_zero():
    assert truncate_number(7) == 0.0


# Caminhos e valores-limite numéricos com a operação módulo

def test_r1_limite_logo_abaixo_de_um_inteiro():
    assert truncate_number(2.9999999) == pytest.approx(0.9999999, abs=1e-9)


def test_r1_limite_exatamente_no_inteiro_seguinte():
    assert truncate_number(3.0) == 0.0


def test_r1_limite_logo_acima_de_um_inteiro():
    assert truncate_number(3.0000001) == pytest.approx(0.0000001, abs=1e-9)


def test_r1_pequeno_valor_positivo():
    assert truncate_number(1e-10) == pytest.approx(1e-10)


def test_r1_valor_proximo_de_zero_negativo_mantem_comportamento_do_modulo():
    # Comportamento atual: Python's % segue o sinal do divisor (1.0),
    # então -0.5 % 1.0 == 0.5. Este teste fixa esse comportamento.
    assert truncate_number(-0.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-3.0) == 0.0


def test_r1_negativo_com_parte_decimal():
    # -3.5 % 1.0 == 0.5 em Python
    assert truncate_number(-3.5) == 0.5


def test_r1_infinito_gera_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_nan_propaga_nan():
    assert math.isnan(truncate_number(float("nan")))


def test_r1_tipos_invalidos_levantam_erro():
    with pytest.raises(TypeError):
        truncate_number("3.5")
    with pytest.raises(TypeError):
        truncate_number(None)
