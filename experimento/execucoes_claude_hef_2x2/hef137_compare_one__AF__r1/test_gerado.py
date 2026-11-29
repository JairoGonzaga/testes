import pytest

from alvo import compare_one


# R1 — Retorna o maior valor no seu tipo original; retorna None se forem iguais.
# Strings podem representar números reais com "." ou "," como separador decimal.


def test_r1_int_vs_float_retorna_maior_float():
    # compare_one(1, 2.5) ➞ 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_float_retorna_maior_float_invertido():
    assert compare_one(2.5, 1) == 2.5


def test_r1_int_vs_string_com_virgula_retorna_string():
    # compare_one(1, "2,3") ➞ "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_com_virgula_vs_string_retorna_string_maior():
    # compare_one("5,1", "6") ➞ "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_string_vs_int_iguais_retorna_none():
    # compare_one("1", 1) ➞ None
    assert compare_one("1", 1) is None


def test_r1_inteiros_iguais_retorna_none():
    assert compare_one(3, 3) is None


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_strings_iguais_com_separadores_diferentes_retorna_none():
    # "2,5" e "2.5" representam o mesmo número real
    assert compare_one("2,5", "2.5") is None


def test_r1_string_com_ponto_decimal_retorna_string_maior():
    assert compare_one("1.5", "1.25") == "1.5"


def test_r1_string_com_virgula_menor_retorna_outro_valor():
    assert compare_one("0,5", 1) == 1


def test_r1_retorno_preserva_tipo_original_string():
    resultado = compare_one("7,2", 3)
    assert resultado == "7,2"
    assert isinstance(resultado, str)


def test_r1_retorno_preserva_tipo_original_int():
    resultado = compare_one(10, "9,9")
    assert resultado == 10
    assert isinstance(resultado, int)


def test_r1_retorno_preserva_tipo_original_float():
    resultado = compare_one(2.5, 2)
    assert resultado == 2.5
    assert isinstance(resultado, float)


def test_r1_valores_negativos():
    assert compare_one(-1, -2.5) == -1
    assert compare_one("-3,5", -3) == -3


def test_r1_zero_e_valores_proximos_de_zero():
    assert compare_one(0, "0,1") == "0,1"
    assert compare_one(0, "0,0") is None
