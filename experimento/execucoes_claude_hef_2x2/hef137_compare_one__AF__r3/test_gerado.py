import pytest
from alvo import compare_one


# R1 — Retorna o maior valor no seu tipo original; None se forem iguais.

def test_r1_int_vs_float_retorna_float_maior():
    # compare_one(1, 2.5) ➞ 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_float_retorna_int_maior():
    # Mantém o tipo original do maior valor (int)
    assert compare_one(3, 2.5) == 3


def test_r1_int_vs_string_retorna_string_maior_no_tipo_original():
    # compare_one(1, "2,3") ➞ "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_vs_string_com_virgula_e_numero():
    # compare_one("5,1", "6") ➞ "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_string_vs_string_retorna_string_maior_com_virgula():
    assert compare_one("5,1", "5,2") == "5,2"


def test_r1_string_vs_string_com_ponto_decimal():
    assert compare_one("1.5", "1.25") == "1.5"


def test_r1_string_representa_numero_real_com_ponto_ou_virgula_mesmo_valor():
    # Ponto e vírgula representam o mesmo real: valores iguais -> None
    assert compare_one("2.5", "2,5") is None


def test_r1_string_numerica_maior_que_int_retorna_string():
    assert compare_one("10,5", 9) == "10,5"


def test_r1_int_vs_string_iguais_retorna_none():
    # compare_one("1", 1) ➞ None
    assert compare_one("1", 1) is None


def test_r1_ints_iguais_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_ints_retorna_maior_inteiro():
    assert compare_one(7, 3) == 7
    assert compare_one(3, 7) == 7


def test_r1_negativos_retornam_maior():
    assert compare_one(-5, -2) == -2
    assert compare_one("-5,5", "-2") == "-2"


def test_r1_zero_e_valores_proximos_de_zero():
    assert compare_one(0, -0.5) == 0
    assert compare_one(0, "0,1") == "0,1"


def test_r1_float_vs_string_retorna_maior_no_tipo_original():
    assert compare_one(1.5, "2,75") == "2,75"
    assert compare_one("2,75", 1.5) == "2,75"


def test_r1_fronteira_valores_quase_iguais():
    assert compare_one(1.0000001, 1) == 1.0000001
    assert compare_one("1,0000001", "1,0") == "1,0000001"
