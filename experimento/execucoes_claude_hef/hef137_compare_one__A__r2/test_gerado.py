import pytest
from alvo import compare_one


# R1 — Retorna o maior valor no seu tipo original; None se iguais.

def test_r1_int_vs_float_retorna_float_maior():
    # Exemplo da docstring: compare_one(1, 2.5) ➞ 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_float_vs_int_retorna_float_maior():
    assert compare_one(2.5, 1) == 2.5


def test_r1_int_vs_int_retorna_maior():
    assert compare_one(3, 7) == 7
    assert compare_one(7, 3) == 7


def test_r1_float_vs_float_retorna_maior():
    assert compare_one(1.5, 2.5) == 2.5
    assert compare_one(2.5, 1.5) == 2.5


def test_r1_iguais_inteiros_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_iguais_float_e_int_retorna_none():
    # Valores numericamente iguais são considerados iguais
    assert compare_one(2, 2.0) is None


def test_r1_iguais_strings_retorna_none():
    assert compare_one("3,5", "3.5") is None


def test_r1_string_com_virgula_vs_int_retorna_string():
    # Exemplo da docstring: compare_one(1, "2,3") ➞ "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_vs_string_com_virgula_retorna_maior_como_string():
    # Exemplo da docstring: compare_one("5,1", "6") ➞ "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_string_com_ponto_decimal_retorna_string_original():
    assert compare_one("1.5", 1) == "1.5"


def test_r1_string_vs_int_igual_retorna_none():
    # Exemplo da docstring: compare_one("1", 1) ➞ None
    assert compare_one("1", 1) is None


def test_r1_string_virgula_vs_float_maior_retorna_string():
    assert compare_one("2,5", 1.0) == "2,5"


def test_r1_string_virgula_vs_float_menor_retorna_float():
    assert compare_one("0,5", 1.0) == 1.0


def test_r1_negativos_retornam_maior():
    assert compare_one(-3, -1) == -1
    assert compare_one(-1.5, -2) == -1.5


def test_r1_negativo_vs_positivo():
    assert compare_one(-5, 2) == 2


def test_r1_zero_vs_negativo():
    assert compare_one(0, -0.5) == 0


def test_r1_fronteira_diferenca_minima_float():
    assert compare_one(1.0, 1.0000001) == 1.0000001


def test_r1_string_negativa_com_virgula():
    assert compare_one("-1,5", "-2") == "-1,5"


def test_r1_string_com_virgula_iguais_a_float_retorna_none():
    assert compare_one("2,5", 2.5) is None


def test_r1_tipo_de_retorno_preserva_tipo_original_string():
    resultado = compare_one("5,1", "6")
    assert isinstance(resultado, str)
    assert resultado == "6"


def test_r1_tipo_de_retorno_preserva_tipo_original_float():
    resultado = compare_one(1, 2.5)
    assert isinstance(resultado, float)
