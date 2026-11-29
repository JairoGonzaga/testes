import math

import pytest

from alvo import truncate_number


# R1 - Retorna a parte decimal de um número de ponto flutuante positivo
# (number % 1.0). Exemplo da docstring: truncate_number(3.5) == 0.5


def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_parte_decimal_simples():
    assert truncate_number(1.25) == 0.25


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(7.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_numero_menor_que_um_retorna_proprio_valor():
    assert truncate_number(0.75) == 0.75


def test_r1_valor_proximo_de_um_pela_esquerda():
    assert truncate_number(0.999) == pytest.approx(0.999)


def test_r1_valor_exatamente_um_retorna_zero():
    assert truncate_number(1.0) == 0.0


def test_r1_valor_logo_acima_de_um():
    assert truncate_number(1.001) == pytest.approx(0.001)


def test_r1_inteiro_grande_retorna_zero():
    assert truncate_number(1_000_000.0) == 0.0


def test_r1_parte_decimal_de_numero_grande():
    assert truncate_number(123456.75) == 0.75


def test_r1_inteiro_passado_como_int_funciona():
    assert truncate_number(5) == 0.0


def test_r1_int_com_resto_nao_aplicavel_ao_retorno_float():
    # int % float produz float; ints são aceitos pelo código atual
    resultado = truncate_number(7)
    assert isinstance(resultado, float)
    assert resultado == 0.0


def test_r1_retorno_é_float_para_entrada_float():
    assert isinstance(truncate_number(3.5), float)


# R1 (entradas negativas) - o código atual usa % do Python, que para
# negativos retorna um valor no intervalo [0, 1). A docstring fala de
# números positivos, mas o comportamento atual é fixado aqui.


def test_r1_negativo_com_parte_fracionaria():
    # -3.5 % 1.0 == 0.5 em Python
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    assert truncate_number(-0.25) == pytest.approx(0.75)


def test_r1_negativo_menor_que_menos_um():
    assert truncate_number(-1.5) == 0.5


# Entradas especiais de ponto flutuante


def test_r1_infinito_positivo_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_infinito_negativo_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


# Entradas inválidas: o código atual não valida tipo, então tipos não
# numéricos levantam TypeError vindo do operador % do Python.


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])
