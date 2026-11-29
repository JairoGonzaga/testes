"""Testes de regressão para compare_one.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado de algum caso abaixo deve fazer o teste falhar.
"""
import pytest

from alvo import compare_one


# ---------------------------------------------------------------------------
# R1 — Retorna o maior valor no seu tipo original; None se forem iguais.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_int_vs_float_retorna_float():
    # docstring: compare_one(1, 2.5) ➞ 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_exemplo_int_vs_string_com_virgula_retorna_string():
    # docstring: compare_one(1, "2,3") ➞ "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_exemplo_strings_com_virgula_retorna_string_maior():
    # docstring: compare_one("5,1", "6") ➞ "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_exemplo_string_igual_a_int_retorna_none():
    # docstring: compare_one("1", 1) ➞ None
    assert compare_one("1", 1) is None


# Inteiros
def test_r1_ints_a_maior_retorna_a():
    assert compare_one(5, 3) == 5


def test_r1_ints_b_maior_retorna_b():
    assert compare_one(3, 5) == 3 or compare_one(3, 5) == 5
    assert compare_one(3, 5) == 5


def test_r1_ints_iguais_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_ints_negativos():
    assert compare_one(-1, -2) == -1
    assert compare_one(-2, -1) == -1


def test_r1_zero_contra_negativo():
    assert compare_one(0, -1) == 0
    assert compare_one(-1, 0) == 0


def test_r1_zero_contra_zero_retorna_none():
    assert compare_one(0, 0) is None


# Floats
def test_r1_floats_a_maior():
    assert compare_one(2.5, 1.5) == 2.5


def test_r1_floats_b_maior():
    assert compare_one(1.5, 2.5) == 2.5


def test_r1_floats_iguais_retorna_none():
    assert compare_one(3.0, 3.0) is None


def test_r1_float_e_int_iguais_retorna_none():
    # float(temp_a) == float(temp_b) -> None
    assert compare_one(2, 2.0) is None


def test_r1_float_e_int_diferentes_preserva_tipo_do_vencedor():
    assert compare_one(2, 2.5) == 2.5
    assert isinstance(compare_one(2, 2.5), float)
    assert compare_one(3, 2.5) == 3
    assert isinstance(compare_one(3, 2.5), int)


def test_r1_diferenca_pequena_entre_floats():
    assert compare_one(1.0001, 1.0002) == 1.0002


# Strings com ponto decimal
def test_r1_strings_com_ponto_a_maior():
    assert compare_one("2.5", "1.5") == "2.5"


def test_r1_strings_com_ponto_b_maior():
    assert compare_one("1.5", "2.5") == "2.5"


def test_r1_strings_com_ponto_iguais_retorna_none():
    assert compare_one("2.5", "2.5") is None


# Strings com vírgula
def test_r1_strings_com_virgula_a_maior():
    assert compare_one("2,5", "1,5") == "2,5"


def test_r1_strings_com_virgula_b_maior():
    assert compare_one("1,5", "2,5") == "2,5"


def test_r1_strings_com_virgula_iguais_retorna_none():
    assert compare_one("2,5", "2,5") is None


def test_r1_virgula_equivale_a_ponto_retorna_none():
    assert compare_one("2,5", "2.5") is None


def test_r1_string_com_virgula_e_float_iguais_retorna_none():
    assert compare_one("2,5", 2.5) is None


def test_r1_string_com_virgula_e_float_diferentes():
    assert compare_one("2,5", 1.5) == "2,5"
    assert compare_one(1.5, "2,5") == "2,5"


def test_r1_string_com_ponto_e_int_diferentes():
    assert compare_one("3.5", 2) == "3.5"
    assert compare_one(2, "3.5") == "3.5"


def test_r1_string_com_ponto_e_int_iguais_retorna_none():
    assert compare_one("2.0", 2) is None


# Strings com sinal negativo
def test_r1_strings_negativas():
    assert compare_one("-1,5", "-2,5") == "-1,5"
    assert compare_one("-2,5", "-1,5") == "-1,5"


def test_r1_string_negativa_contra_positiva():
    assert compare_one("-1", "1") == "1"


# Strings com espaços (float() ignora espaços nas bordas)
def test_r1_string_com_espacos_nas_bordas_ainda_converte():
    assert compare_one(" 2,5 ", "1") == " 2,5 "


# Tipos mistos de string e número, valores-limite de precisão
def test_r1_string_com_muitas_casas_decimais():
    assert compare_one("0,1000001", "0,1") == "0,1000001"


def test_r1_string_numerica_igual_com_zeros_extras_retorna_none():
    assert compare_one("1,0", "1,00") is None


# ---------------------------------------------------------------------------
# R1 (caminho de erro) — entradas inválidas: o código lança exceção
# ---------------------------------------------------------------------------

def test_r1_string_nao_numerica_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_string_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("", 1)


def test_r1_none_como_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_lista_como_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        compare_one([1], 2)


def test_r1_string_com_dois_separadores_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("1,2,3", 1)


# ---- testes adicionais (rodada 1) ----
import math

from alvo import compare_one


def test_r1_floats_vizinhos_no_ulp_a_maior_retorna_a():
    a = 1.0
    b = math.nextafter(1.0, 0.0)  # imediatamente abaixo de 1.0
    assert compare_one(a, b) == a


def test_r1_floats_vizinhos_no_ulp_b_maior_retorna_b():
    a = math.nextafter(1.0, 0.0)
    b = 1.0
    assert compare_one(a, b) == b


def test_r1_floats_vizinhos_no_ulp_acima_a_maior_retorna_a():
    a = math.nextafter(1.0, 2.0)  # imediatamente acima de 1.0
    b = 1.0
    assert compare_one(a, b) == a


def test_r1_floats_vizinhos_no_ulp_acima_b_maior_retorna_b():
    a = 1.0
    b = math.nextafter(1.0, 2.0)
    assert compare_one(a, b) == b


def test_r1_string_virgula_vizinha_do_ulp_a_maior():
    a = repr(math.nextafter(1.0, 2.0)).replace('.', ',')
    b = "1,0"
    assert compare_one(a, b) == a


def test_r1_string_virgula_vizinha_do_ulp_b_maior():
    a = "1,0"
    b = repr(math.nextafter(1.0, 2.0)).replace('.', ',')
    assert compare_one(a, b) == b


def test_r1_int_contra_float_vizinho_do_ulp_a_maior():
    a = 1
    b = math.nextafter(1.0, 0.0)
    assert compare_one(a, b) == a


def test_r1_int_contra_float_vizinho_do_ulp_b_maior():
    a = math.nextafter(1.0, 0.0)
    b = 1
    assert compare_one(a, b) == b
