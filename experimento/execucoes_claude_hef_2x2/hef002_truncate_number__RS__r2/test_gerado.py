import math

import pytest

from alvo import truncate_number


# R1 - Retorna a parte decimal de um número (number % 1.0)

def test_r1_exemplo_da_docstring_3_5_retorna_0_5():
    assert truncate_number(3.5) == 0.5


def test_r1_parte_decimal_de_numero_com_fracao_pequena():
    assert truncate_number(1.25) == 0.25


def test_r1_parte_decimal_de_numero_com_fracao_grande():
    assert truncate_number(9.75) == 0.75


def test_r1_inteiro_positivo_retorna_zero():
    assert truncate_number(7.0) == 0.0


def test_r1_zero_retorna_zero():
    assert truncate_number(0.0) == 0.0


def test_r1_valor_menor_que_um_retorna_ele_mesmo():
    assert truncate_number(0.5) == 0.5


def test_r1_valor_pequeno_positivo_retorna_ele_mesmo():
    assert truncate_number(0.001) == 0.001


def test_r1_resultado_sempre_menor_que_um_para_positivos():
    assert truncate_number(12.999) < 1.0


def test_r1_resultado_nao_negativo_para_positivos():
    assert truncate_number(123.456) >= 0.0


def test_r1_inteiro_grande_retorna_zero():
    assert truncate_number(1_000_000.0) == 0.0


def test_r1_fracao_proxima_de_um_preserva_valor():
    assert truncate_number(4.999) == pytest.approx(0.999)


# R1 - Comportamento com numeros negativos (number % 1.0 do Python)

def test_r1_negativo_com_fracao_retorna_complemento_positivo():
    # Python: -3.5 % 1.0 == 0.5
    assert truncate_number(-3.5) == 0.5


def test_r1_negativo_inteiro_retorna_zero():
    assert truncate_number(-2.0) == 0.0


def test_r1_negativo_pequeno_retorna_complemento():
    # Python: -0.25 % 1.0 == 0.75
    assert truncate_number(-0.25) == 0.75


def test_r1_negativo_resultado_entre_zero_e_um():
    resultado = truncate_number(-7.3)
    assert 0.0 <= resultado < 1.0


# R1 - Valores-limite e casos especiais de ponto flutuante

def test_r1_zero_negativo_retorna_zero():
    # -0.0 % 1.0 == 0.0 em Python
    assert truncate_number(-0.0) == 0.0


def test_r1_menos_um_retorna_zero():
    assert truncate_number(-1.0) == 0.0


def test_r1_menos_meio_retorna_meio():
    assert truncate_number(-0.5) == 0.5


def test_r1_um_retorna_zero():
    assert truncate_number(1.0) == 0.0


def test_r1_valor_logo_abaixo_de_um_nao_zera():
    resultado = truncate_number(0.9999999)
    assert resultado == pytest.approx(0.9999999)
    assert resultado != 0.0


def test_r1_valor_logo_acima_de_um_proximo_de_zero():
    resultado = truncate_number(1.0000001)
    assert resultado == pytest.approx(0.0000001)


def test_r1_inf_retorna_nan():
    assert math.isnan(truncate_number(float("inf")))


def test_r1_menos_inf_retorna_nan():
    assert math.isnan(truncate_number(float("-inf")))


def test_r1_nan_retorna_nan():
    assert math.isnan(truncate_number(float("nan")))


# R1 - Entradas invalidas: o codigo nao valida tipo; comportamento atual do Python

def test_r1_inteiro_python_retorna_float():
    resultado = truncate_number(5)
    assert resultado == 0.0
    assert isinstance(resultado, float)


def test_r1_inteiro_com_resultado_float_zero():
    assert truncate_number(10) == 0.0


def test_r1_booleano_true_retorna_zero():
    # True % 1.0 == 0.0
    assert truncate_number(True) == 0.0


def test_r1_booleano_false_retorna_zero():
    assert truncate_number(False) == 0.0


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number("3.5")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number([3.5])


def test_r1_dict_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number({"valor": 3.5})


def test_r1_complexo_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(3 + 2j)


def test_r1_argumento_ausente_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number()


def test_r1_argumentos_demais_levanta_type_error():
    with pytest.raises(TypeError):
        truncate_number(1.5, 2.5)
