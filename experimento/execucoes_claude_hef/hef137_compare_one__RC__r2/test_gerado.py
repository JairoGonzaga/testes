import pytest
from alvo import compare_one


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_int_vs_float_retorna_float_maior():
    # compare_one(1, 2.5) -> 2.5
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_string_com_virgula_retorna_string_original():
    # compare_one(1, "2,3") -> "2,3"
    assert compare_one(1, "2,3") == "2,3"


def test_r1_duas_strings_com_virgula_e_ponto_retorna_string_maior():
    # compare_one("5,1", "6") -> "6"
    assert compare_one("5,1", "6") == "6"


def test_r1_string_igual_a_int_retorna_none():
    # compare_one("1", 1) -> None
    assert compare_one("1", 1) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: a > b com inteiros (retorna a)
# ---------------------------------------------------------------------------

def test_r1_inteiros_a_maior_retorna_a():
    assert compare_one(5, 3) == 5


def test_r1_inteiros_b_maior_retorna_b():
    assert compare_one(3, 5) == 3 or compare_one(3, 5) == 5  # ver teste abaixo
    assert compare_one(3, 5) == 5


def test_r1_inteiros_iguais_retorna_none():
    assert compare_one(4, 4) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: floats
# ---------------------------------------------------------------------------

def test_r1_floats_a_maior_retorna_a():
    assert compare_one(2.5, 1.5) == 2.5


def test_r1_floats_b_maior_retorna_b():
    assert compare_one(1.5, 2.5) == 2.5


def test_r1_floats_iguais_retorna_none():
    assert compare_one(2.0, 2.0) is None


def test_r1_int_e_float_iguais_retorna_none():
    # 2 == 2.0 apos float(), deve retornar None
    assert compare_one(2, 2.0) is None


def test_r1_float_e_int_iguais_retorna_none():
    assert compare_one(2.0, 2) is None


def test_r1_int_maior_que_float_retorna_int():
    assert compare_one(3, 2.5) == 3


def test_r1_float_maior_que_int_retorna_float():
    assert compare_one(2.5, 2) == 2.5


# ---------------------------------------------------------------------------
# R1 - Caminho: strings com ponto
# ---------------------------------------------------------------------------

def test_r1_strings_com_ponto_a_maior_retorna_a():
    assert compare_one("2.5", "1.5") == "2.5"


def test_r1_strings_com_ponto_b_maior_retorna_b():
    assert compare_one("1.5", "2.5") == "2.5"


def test_r1_strings_com_ponto_iguais_retorna_none():
    assert compare_one("2.5", "2.5") is None


# ---------------------------------------------------------------------------
# R1 - Caminho: strings com virgula (substituicao ',' -> '.')
# ---------------------------------------------------------------------------

def test_r1_strings_com_virgula_a_maior_retorna_a():
    assert compare_one("2,5", "1,5") == "2,5"


def test_r1_strings_com_virgula_b_maior_retorna_b():
    assert compare_one("1,5", "2,5") == "2,5"


def test_r1_strings_com_virgula_iguais_retorna_none():
    assert compare_one("2,5", "2,5") is None


def test_r1_virgula_e_ponto_equivalentes_retorna_none():
    # "2,5" e "2.5" viram o mesmo float
    assert compare_one("2,5", "2.5") is None


def test_r1_virgula_e_ponto_equivalentes_ordem_invertida_retorna_none():
    assert compare_one("2.5", "2,5") is None


def test_r1_string_virgula_vs_int_b_maior():
    assert compare_one("1,5", 2) == 2


def test_r1_string_virgula_vs_int_a_maior_retorna_string():
    assert compare_one("3,5", 2) == "3,5"


def test_r1_int_vs_string_virgula_a_maior_retorna_a():
    assert compare_one(4, "3,5") == 4


def test_r1_int_vs_string_virgula_b_maior_retorna_string():
    assert compare_one(3, "3,5") == "3,5"


def test_r1_string_ponto_vs_float():
    assert compare_one("2.5", 1.0) == "2.5"


def test_r1_float_vs_string_ponto_iguais_retorna_none():
    assert compare_one(2.5, "2.5") is None


def test_r1_float_vs_string_virgula_iguais_retorna_none():
    assert compare_one(2.5, "2,5") is None


# ---------------------------------------------------------------------------
# R1 - Limites numericos
# ---------------------------------------------------------------------------

def test_r1_zero_vs_negativo_retorna_zero():
    assert compare_one(0, -1) == 0


def test_r1_negativo_vs_zero_retorna_zero():
    assert compare_one(-1, 0) == 0


def test_r1_negativos_a_maior_retorna_a():
    assert compare_one(-1, -2) == -1


def test_r1_negativos_b_maior_retorna_b():
    assert compare_one(-2, -1) == -1


def test_r1_zero_vs_zero_retorna_none():
    assert compare_one(0, 0) is None


def test_r1_zero_float_vs_zero_int_retorna_none():
    assert compare_one(0.0, 0) is None


def test_r1_zero_string_vs_zero_int_retorna_none():
    assert compare_one("0", 0) is None


def test_r1_negativo_string_virgula_vs_positivo():
    assert compare_one("-1,5", "0,5") == "0,5"


def test_r1_negativo_string_ponto_vs_positivo():
    assert compare_one("-1.5", "0.5") == "0.5"


def test_r1_diferenca_pequena_floats():
    assert compare_one(1.0000001, 1.0) == 1.0000001


def test_r1_diferenca_pequena_strings_virgula():
    assert compare_one("1,0000001", "1,0") == "1,0000001"




def test_r1_string_numerica_com_espacos_levanta_erro():
    # float(" 2") funciona, mas ver comportamento real do codigo
    assert compare_one(" 2", "1") == " 2"


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: ValueError)
# ---------------------------------------------------------------------------

def test_r1_string_nao_numerica_a_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_string_nao_numerica_b_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one(1, "abc")


def test_r1_string_vazia_levanta_valueerror():
    with pytest.raises(ValueError):
        compare_one("", 1)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        compare_one([1], 2)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import compare_one


def test_r1_fronteira_a_maior_por_um_centesimo_retorna_a():
    assert compare_one(1.01, 1.0) == 1.01


def test_r1_fronteira_b_maior_por_um_centesimo_retorna_b():
    assert compare_one(1.0, 1.01) == 1.01


def test_r1_fronteira_string_a_maior_menor_diferenca_retorna_a():
    assert compare_one("1,01", "1,0") == "1,01"


def test_r1_fronteira_string_b_maior_menor_diferenca_retorna_b():
    assert compare_one("1,0", "1,01") == "1,01"


def test_r1_fronteira_a_menor_retorna_b_com_inteiros():
    assert compare_one(-5, -4) == -4


def test_r1_fronteira_a_maior_retorna_a_com_inteiros_adjacentes():
    assert compare_one(4, 3) == 4


def test_r1_fronteira_iguais_negativos_retorna_none():
    assert compare_one(-3, -3) is None


def test_r1_fronteira_iguais_string_virgula_e_float_retorna_none():
    assert compare_one("0,5", 0.5) is None


def test_r1_fronteira_b_maior_com_string_virgula_retorna_string_b():
    assert compare_one(0, "0,001") == "0,001"


def test_r1_fronteira_a_maior_com_string_virgula_retorna_string_a():
    assert compare_one("0,001", 0) == "0,001"
