import pytest
from alvo import compare_one


# R1 - Comportamento principal: retorna o maior valor no tipo original

def test_r1_int_vs_float_retorna_float_maior():
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_str_retorna_str_maior():
    assert compare_one(1, "2,3") == "2,3"


def test_r1_str_vs_str_retorna_str_maior():
    assert compare_one("5,1", "6") == "6"


def test_r1_str_igual_a_int_retorna_none():
    assert compare_one("1", 1) is None


def test_r1_primeiro_argumento_maior_retorna_a():
    assert compare_one(3, 2) == 3


def test_r1_segundo_argumento_maior_retorna_b():
    assert compare_one(2, 3) == 3


def test_r1_inteiros_iguais_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_int_e_float_iguais_retorna_none():
    assert compare_one(2, 2.0) is None


def test_r1_strings_iguais_com_ponto_e_virgula_retornam_none():
    assert compare_one("2.5", "2,5") is None


def test_r1_strings_iguais_retornam_none():
    assert compare_one("3", "3") is None


def test_r1_float_vs_str_retorna_a_quando_maior():
    assert compare_one(3.5, "2,1") == 3.5


def test_r1_float_vs_str_retorna_b_quando_maior():
    assert compare_one(1.5, "2,1") == "2,1"


# R1 - Valores-limite de comparação (lado > e lado <=)

def test_r1_limite_a_maior_por_pouco_retorna_a():
    assert compare_one(1.0001, 1.0) == 1.0001


def test_r1_limite_b_maior_por_pouco_retorna_b():
    assert compare_one(1.0, 1.0001) == 1.0001


def test_r1_limite_igualdade_exata_retorna_none():
    assert compare_one(1.0, 1.0) is None


# R1 - Valores negativos, zero e separadores

def test_r1_negativos_retorna_o_menos_negativo():
    assert compare_one(-3, -2) == -2


def test_r1_negativo_vs_positivo():
    assert compare_one(-1, 1) == 1


def test_r1_zero_vs_negativo_retorna_zero():
    assert compare_one(0, -1) == 0


def test_r1_zero_vs_zero_float_retorna_none():
    assert compare_one(0, 0.0) is None


def test_r1_string_negativa_com_virgula():
    assert compare_one("-1,5", "-2") == "-1,5"


def test_r1_string_com_ponto_decimal_mantem_tipo():
    assert compare_one("1.5", "2.5") == "2.5"


def test_r1_string_com_virgula_retorna_original_com_virgula():
    assert compare_one("5,1", "5.1") is None


def test_r1_string_vs_string_maior_no_primeiro():
    assert compare_one("7,5", "6") == "7,5"


def test_r1_grandes_valores_inteiros():
    assert compare_one(10**12, 10**12 + 1) == 10**12 + 1


def test_r1_retorno_preserva_tipo_int():
    resultado = compare_one(5, 3)
    assert resultado == 5
    assert isinstance(resultado, int)


def test_r1_retorno_preserva_tipo_float():
    resultado = compare_one(1, 2.5)
    assert isinstance(resultado, float)


def test_r1_retorno_preserva_tipo_str():
    resultado = compare_one("5,1", "6")
    assert isinstance(resultado, str)


# Entradas inválidas (comportamento atual: exceção do float())

def test_r1_entrada_invalida_string_nao_numerica_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_entrada_invalida_ambas_nao_numericas_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("x", "y")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_string_vazia_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("", 1)
