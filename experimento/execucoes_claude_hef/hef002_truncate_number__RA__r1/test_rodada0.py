import math

import pytest

from alvo import truncate_number


# R1 — retorna a parte decimal de um número (number % 1.0)


def test_r1_exemplo_da_docstring():
    assert truncate_number(3.5) == 0.5


def test_r1_parte_decimal_de_numero_com_fracao_pequena():
    assert truncate_number(1.25) == 0.25


def test_r1_parte_decimal_de_numero_com_muitas_casas():
    assert truncate_number(9.123456) == pytest.approx(0.123456)


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(7.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_inteiro_como_int_retorna_float():
    resultado = truncate_number(5)
    assert resultado == 0.0
    assert isinstance(resultado, float)


def test_r1_int_com_resto_retorna_float():
    resultado = truncate_number(7)
    assert resultado == 0.0
    assert isinstance(resultado, float)


def test_r1_fracao_proxima_de_um_nao_chega_a_um():
    assert truncate_number(2.999) == pytest.approx(0.999)


def test_r1_valor_muito_pequeno_positivo():
    assert truncate_number(0.0001) == pytest.approx(0.0001)


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    for valor in [0.1, 1.9, 12.75, 100.001, 1e6 + 0.5]:
        assert 0.0 <= truncate_number(valor) < 1.0


# R1 — valores-limite e casos especiais de float


def test_r1_um_exato_retorna_zero():
    assert truncate_number(1.0) == 0.0


def test_r1_meio_entre_inteiros():
    assert truncate_number(0.5) == 0.5


def test_r1_numero_grande_com_fracao():
    assert truncate_number(1e15 + 0.5) == 0.5


def test_r1_numero_grande_inteiro_retorna_zero():
    assert truncate_number(1e20) == 0.0


def test_r1_menor_double_positivo_normal():
    assert truncate_number(5e-324) == 5e-324


def test_r1_infinito_positivo_retorna_nan():
    resultado = truncate_number(float("inf"))
    assert math.isnan(resultado)


def test_r1_nan_retorna_nan():
    resultado = truncate_number(float("nan"))
    assert math.isnan(resultado)


# R1 — entradas negativas (código atual não as trata explicitamente;
# fixa o comportamento de Python para % com operandos negativos)


def test_r1_negativo_com_fracao_usa_modulo_python():
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-4.0) == 0.0


def test_r1_negativo_pequeno():
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_infinito_retorna_nan():
    resultado = truncate_number(float("-inf"))
    assert math.isnan(resultado)


# R1 — entradas inválidas (o código delega ao operador %, que levanta TypeError)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])
