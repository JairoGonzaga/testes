import math

import pytest

from alvo import truncate_number


# R1 — Retorna a parte decimal de um número (number % 1.0)


def test_r1_exemplo_da_docstring_3_5():
    assert truncate_number(3.5) == 0.5


def test_r1_parte_inteira_zero_retorna_proprio_valor():
    assert truncate_number(0.25) == 0.25


def test_r1_numero_inteiro_positivo_retorna_zero():
    assert truncate_number(7.0) == 0.0


def test_r1_inteiro_como_int_retorna_zero_float():
    result = truncate_number(7)
    assert result == 0.0
    assert isinstance(result, float)


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for value in [0.1, 1.9, 2.75, 10.999, 123.456]:
        result = truncate_number(value)
        assert 0.0 <= result < 1.0


def test_r1_valor_proximo_de_um_por_baixo():
    result = truncate_number(0.9999999)
    assert result == pytest.approx(0.9999999)
    assert result < 1.0


def test_r1_valor_logo_acima_de_inteiro():
    assert truncate_number(4.0000001) == pytest.approx(0.0000001)


def test_r1_valores_grandes_mantem_parte_fracionaria():
    assert truncate_number(1e15 + 0.5) == 0.5


def test_r1_numero_pequeno_positivo():
    assert truncate_number(1e-10) == pytest.approx(1e-10)


def test_r1_valor_exatamente_representavel_em_binario():
    assert truncate_number(2.125) == 0.125


def test_r1_inteiro_grande_retorna_zero():
    assert truncate_number(1e20) == 0.0


# Comportamento para entradas negativas (fixado conforme o código atual,
# que usa o operador % do Python, cujo resultado é sempre não negativo)


def test_r1_negativo_com_fracao_usa_modulo_python():
    # -3.5 % 1.0 == 0.5 em Python
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento_para_um():
    # -0.25 % 1.0 == 0.75 em Python
    assert truncate_number(-0.25) == 0.75


# Entradas inválidas / especiais


def test_r1_nan_propaga_nan():
    result = truncate_number(float("nan"))
    assert math.isnan(result)


def test_r1_infinito_positivo_retorna_nan():
    result = truncate_number(float("inf"))
    assert math.isnan(result)


def test_r1_infinito_negativo_retorna_nan():
    result = truncate_number(float("-inf"))
    assert math.isnan(result)


def test_r1_tipo_invalido_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])
