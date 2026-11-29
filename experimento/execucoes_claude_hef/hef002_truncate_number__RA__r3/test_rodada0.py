import math

import pytest

from alvo import truncate_number


# R1 — Retornar a parte decimal (number % 1.0) de um número em ponto flutuante.


def test_r1_exemplo_da_docstring_3_5():
    assert truncate_number(3.5) == 0.5


def test_r1_inteiro_positivo_sem_parte_decimal_retorna_zero():
    assert truncate_number(3.0) == 0.0


def test_r1_parte_decimal_pequena():
    assert truncate_number(2.25) == 0.25


def test_r1_parte_decimal_maior_que_metade():
    assert truncate_number(7.875) == 0.875


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for value in [0.1, 1.999, 10.5, 123.456]:
        result = truncate_number(value)
        assert 0.0 <= result < 1.0


# R1 — Valores-limite de zero.


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_zero_inteiro_retorna_zero():
    assert truncate_number(0) == 0.0


def test_r1_valor_proximo_de_zero_positivo():
    assert truncate_number(1e-9) == pytest.approx(1e-9)


# R1 — Valores-limite de inteiros (fronteira entre inteiro e decimal).


def test_r1_logo_abaixo_de_um_inteiro():
    assert truncate_number(0.999999) == pytest.approx(0.999999)


def test_r1_exatamente_um():
    assert truncate_number(1.0) == 0.0


def test_r1_logo_acima_de_um_inteiro():
    assert truncate_number(1.000001) == pytest.approx(0.000001)


def test_r1_exatamente_dois():
    assert truncate_number(2.0) == 0.0


# R1 — Números negativos (comportamento atual de number % 1.0 em Python).


def test_r1_negativo_com_parte_decimal_retorna_complemento_positivo():
    # -3.5 % 1.0 == 0.5 em Python (módulo com sinal do divisor)
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno():
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_zero_retorna_zero():
    result = truncate_number(-0.0)
    assert result == 0.0


# R1 — Entradas especiais de ponto flutuante.


def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(math.inf))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(-math.inf))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(math.nan))


# R1 — Entradas inválidas (tipo não numérico).


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])
