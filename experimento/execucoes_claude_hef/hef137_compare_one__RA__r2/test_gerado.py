import pytest
from alvo import compare_one


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_int_vs_float_retorna_float_maior():
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_string_com_virgula_retorna_string_maior():
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_com_virgula_vs_string_retorna_string_maior():
    assert compare_one("5,1", "6") == "6"


def test_r1_string_vs_int_iguais_retorna_none():
    assert compare_one("1", 1) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: comparação de inteiros (ramo "a" maior e ramo "b" maior)
# ---------------------------------------------------------------------------

def test_r1_ints_a_maior_retorna_a():
    assert compare_one(5, 3) == 5


def test_r1_ints_b_maior_retorna_b():
    assert compare_one(3, 5) == 3 or compare_one(3, 5) == 5
    assert compare_one(3, 5) == 5


def test_r1_ints_iguais_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_ints_negativos_a_maior_retorna_a():
    assert compare_one(-1, -5) == -1


def test_r1_ints_negativos_b_maior_retorna_b():
    assert compare_one(-5, -1) == -1


def test_r1_zero_vs_negativo_retorna_zero():
    assert compare_one(0, -1) == 0


def test_r1_zero_vs_positivo_retorna_positivo():
    assert compare_one(0, 1) == 1


# ---------------------------------------------------------------------------
# R1 - Caminho: floats
# ---------------------------------------------------------------------------

def test_r1_floats_a_maior_retorna_a():
    assert compare_one(2.5, 1.5) == 2.5


def test_r1_floats_b_maior_retorna_b():
    assert compare_one(1.5, 2.5) == 2.5


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_float_vs_int_iguais_retorna_none():
    assert compare_one(2.0, 2) is None


def test_r1_float_vs_int_a_maior_retorna_a():
    assert compare_one(3.5, 2) == 3.5


def test_r1_int_vs_float_b_maior_retorna_b():
    assert compare_one(2, 3.5) == 3.5


# ---------------------------------------------------------------------------
# R1 - Caminho: strings com ponto decimal
# ---------------------------------------------------------------------------

def test_r1_strings_com_ponto_a_maior_retorna_a():
    assert compare_one("2.5", "1.5") == "2.5"


def test_r1_strings_com_ponto_b_maior_retorna_b():
    assert compare_one("1.5", "2.5") == "2.5"


def test_r1_strings_com_ponto_iguais_retorna_none():
    assert compare_one("2.5", "2.5") is None


# ---------------------------------------------------------------------------
# R1 - Caminho: strings com vírgula decimal (substituição ',' -> '.')
# ---------------------------------------------------------------------------

def test_r1_strings_com_virgula_a_maior_retorna_a():
    assert compare_one("2,5", "1,5") == "2,5"


def test_r1_strings_com_virgula_b_maior_retorna_b():
    assert compare_one("1,5", "2,5") == "2,5"


def test_r1_strings_com_virgula_iguais_retorna_none():
    assert compare_one("2,5", "2,5") is None


def test_r1_virgula_e_ponto_equivalentes_retorna_none():
    assert compare_one("2,5", "2.5") is None


def test_r1_virgula_vs_ponto_a_maior_retorna_a():
    assert compare_one("3,5", "2.5") == "3,5"


def test_r1_virgula_vs_ponto_b_maior_retorna_b():
    assert compare_one("2,5", "3.5") == "3.5"


def test_r1_string_virgula_vs_float_b_maior_retorna_b():
    assert compare_one("2,5", 3.0) == 3.0


def test_r1_float_vs_string_virgula_a_maior_retorna_a():
    assert compare_one(3.0, "2,5") == 3.0


def test_r1_string_com_virgula_vs_int_b_maior_retorna_b():
    assert compare_one("1,5", 2) == 2


def test_r1_int_vs_string_com_virgula_a_maior_retorna_a():
    assert compare_one(3, "2,5") == 3


# ---------------------------------------------------------------------------
# R1 - Caminho: string sem separador decimal
# ---------------------------------------------------------------------------

def test_r1_string_inteira_vs_int_iguais_retorna_none():
    assert compare_one("7", 7) is None


def test_r1_strings_inteiras_a_maior_retorna_a():
    assert compare_one("10", "9") == "10"


def test_r1_strings_inteiras_b_maior_retorna_b():
    assert compare_one("9", "10") == "10"


def test_r1_strings_comparadas_numericamente_nao_lexicograficamente():
    # "10" > "9" numericamente, mas "10" < "9" lexicograficamente
    assert compare_one("10", "9") == "10"


# ---------------------------------------------------------------------------
# R1 - Caminho: valores-limite de igualdade com string/float
# ---------------------------------------------------------------------------

def test_r1_string_e_float_diferenca_minima_a_maior():
    assert compare_one("1,0001", 1.0) == "1,0001"


def test_r1_string_e_float_diferenca_minima_b_maior():
    assert compare_one("1,0", 1.0001) == 1.0001


def test_r1_string_igual_a_float_retorna_none():
    assert compare_one("1,0", 1.0) is None


def test_r1_comparacao_nao_depende_da_ordem_para_igualdade():
    assert compare_one(1.0, "1,0") is None
    assert compare_one("1,0", 1.0) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: tipo do retorno preserva o tipo original do vencedor
# ---------------------------------------------------------------------------

def test_r1_retorno_preserva_tipo_string_quando_string_vence():
    result = compare_one(1, "2,3")
    assert isinstance(result, str)
    assert result == "2,3"


def test_r1_retorno_preserva_tipo_int_quando_int_vence():
    result = compare_one(5, 2)
    assert isinstance(result, int)
    assert result == 5


def test_r1_retorno_preserva_tipo_float_quando_float_vence():
    result = compare_one(5.5, 2)
    assert isinstance(result, float)
    assert result == 5.5


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: propaga ValueError)
# ---------------------------------------------------------------------------

def test_r1_string_nao_numerica_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_string_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("", 1)


def test_r1_ambos_nao_numericos_levanta_value_error():
    with pytest.raises(ValueError):
        compare_one("x", "y")


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_lista_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        compare_one([1], 2)
