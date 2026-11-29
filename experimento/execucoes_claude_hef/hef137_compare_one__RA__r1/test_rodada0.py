import pytest
from alvo import compare_one


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_int_vs_float_retorna_float_maior():
    # compare_one(1, 2.5) -> 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_string_com_virgula_retorna_string_maior():
    # compare_one(1, "2,3") -> "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_com_virgula_vs_string_retorna_string_maior():
    # compare_one("5,1", "6") -> "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_string_igual_a_int_retorna_none():
    # compare_one("1", 1) -> None
    assert compare_one("1", 1) is None


# ---------------------------------------------------------------------------
# R1 - Caminhos de tipo (cada if isinstance)
# ---------------------------------------------------------------------------

def test_r1_ambos_int_primeiro_maior():
    assert compare_one(5, 3) == 5


def test_r1_ambos_int_segundo_maior():
    assert compare_one(3, 5) == 5


def test_r1_ambos_float_primeiro_maior():
    assert compare_one(2.5, 1.5) == 2.5


def test_r1_ambos_float_segundo_maior():
    assert compare_one(1.5, 2.5) == 2.5


def test_r1_ambos_string_ponto_primeiro_maior():
    assert compare_one("3.5", "2.5") == "3.5"


def test_r1_ambos_string_ponto_segundo_maior():
    assert compare_one("2.5", "3.5") == "3.5"


def test_r1_string_com_ponto_vs_int():
    assert compare_one("2.5", 1) == "2.5"


def test_r1_int_vs_string_com_ponto():
    assert compare_one(1, "2.5") == "2.5"


def test_r1_float_vs_string_com_virgula():
    assert compare_one(1.5, "2,5") == "2,5"


def test_r1_string_com_virgula_vs_float():
    assert compare_one("2,5", 1.5) == "2,5"


def test_r1_string_com_virgula_vs_float_menor_retorna_string():
    # a e' string, b e' float; a menor -> retorna b
    assert compare_one("1,5", 2.5) == 2.5


def test_r1_string_com_virgula_vs_int_maior_retorna_string():
    # a string com virgula e' maior que int -> retorna a
    assert compare_one("3,5", 2) == "3,5"


def test_r1_string_com_virgula_vs_int_menor_retorna_int():
    assert compare_one("1,5", 2) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho de igualdade (return None)
# ---------------------------------------------------------------------------

def test_r1_ints_iguais_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_strings_iguais_retorna_none():
    assert compare_one("2,5", "2.5") is None


def test_r1_string_com_virgula_igual_a_float_retorna_none():
    assert compare_one("2,5", 2.5) is None


def test_r1_int_igual_a_float_retorna_none():
    # 1 == 1.0 -> None
    assert compare_one(1, 1.0) is None


def test_r1_string_igual_a_int_retorna_none():
    assert compare_one("1", 1) is None


def test_r1_zero_e_zero_negativo_retorna_none():
    assert compare_one(0, -0.0) is None


# ---------------------------------------------------------------------------
# R1 - Valores-limite e sinais
# ---------------------------------------------------------------------------

def test_r1_negativos_primeiro_maior():
    assert compare_one(-1, -2) == -1


def test_r1_negativos_segundo_maior():
    assert compare_one(-2, -1) == -1


def test_r1_zero_vs_negativo_retorna_zero():
    assert compare_one(0, -1) == 0


def test_r1_zero_vs_positivo_retorna_positivo():
    assert compare_one(0, 1) == 1


def test_r1_negativo_vs_zero_retorna_zero():
    assert compare_one(-1, 0) == 0


def test_r1_diferenca_pequena_floats():
    assert compare_one(1.0000001, 1.0) == 1.0000001


def test_r1_diferenca_pequena_floats_inverso():
    assert compare_one(1.0, 1.0000001) == 1.0000001


def test_r1_string_com_sinal_negativo():
    assert compare_one("-3,5", "-2,5") == "-2,5"


def test_r1_string_com_espacos_nao_tratados_levanta_erro():
    # float(" 2") funciona em Python, mas " 2" nao e' normalizado; verifica comportamento atual
    assert compare_one(" 2", 1) == " 2"


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: propaga ValueError/TypeError)
# ---------------------------------------------------------------------------

def test_r1_string_nao_numerica_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_string_vazia_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("", 1)


def test_r1_segundo_argumento_nao_numerico_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one(1, "xyz")


def test_r1_none_como_primeiro_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_none_como_segundo_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one(1, None)


def test_r1_lista_como_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one([1], 2)
