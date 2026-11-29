import pytest
from alvo import compare_one


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_int_vs_float_retorna_float_maior():
    # Caminho: ambos não-str, float(a) < float(b) -> retorna b
    assert compare_one(1, 2.5) == 2.5


def test_r1_int_vs_string_com_virgula_retorna_string_maior():
    # Caminho: b é str, vírgula substituída por ponto; retorna b (string original)
    assert compare_one(1, "2,3") == "2,3"


def test_r1_string_com_virgula_vs_string_retorna_string_maior():
    # Caminho: a é str com vírgula; float("5.1") < float("6") -> retorna b
    assert compare_one("5,1", "6") == "6"


def test_r1_string_igual_a_int_retorna_none():
    # Caminho: "1" -> 1.0 == 1.0 -> None
    assert compare_one("1", 1) is None


# ---------------------------------------------------------------------------
# R1 — Ramo `if isinstance(temp_a, str)` (a é str / a não é str)
# ---------------------------------------------------------------------------

def test_r1_a_str_sem_virgula_b_int():
    # a é str sem vírgula: replace não altera; compara 3.0 > 2.0 -> retorna a
    assert compare_one("3", 2) == "3"


def test_r1_a_str_com_virgula_b_float_menor():
    # a str com vírgula maior que b -> retorna a (string original)
    assert compare_one("3,5", 2.0) == "3,5"


def test_r1_a_int_b_str_com_virgula_menor():
    # a não-str, b str com vírgula menor -> retorna a
    assert compare_one(5, "2,5") == 5


# ---------------------------------------------------------------------------
# R1 — Ramo `if isinstance(temp_b, str)` (b é str / b não é str)
# ---------------------------------------------------------------------------

def test_r1_b_str_sem_virgula():
    # b str sem vírgula; 2.0 > 1.0 -> retorna b
    assert compare_one(1, "2") == "2"


def test_r1_b_nao_str_a_str_com_virgula_maior():
    # a str com vírgula maior que b float -> retorna a
    assert compare_one("7,5", 3.0) == "7,5"


# ---------------------------------------------------------------------------
# R1 — Ramo `if float(temp_a) == float(temp_b): return None` (igual / diferente)
# ---------------------------------------------------------------------------

def test_r1_iguais_inteiros_retorna_none():
    assert compare_one(4, 4) is None


def test_r1_iguais_floats_retorna_none():
    assert compare_one(2.5, 2.5) is None


def test_r1_iguais_strings_mesma_forma_retorna_none():
    assert compare_one("2,5", "2,5") is None


def test_r1_iguais_strings_formas_diferentes_retorna_none():
    # "2,5" e "2.5" são iguais após normalização
    assert compare_one("2,5", "2.5") is None


def test_r1_iguais_int_e_string_com_ponto_retorna_none():
    assert compare_one(3, "3.0") is None


def test_r1_iguais_int_e_float_retorna_none():
    assert compare_one(1, 1.0) is None


def test_r1_diferentes_valores_nao_retorna_none():
    assert compare_one(1, 2) is not None


# ---------------------------------------------------------------------------
# R1 — Ramo `return a if float(temp_a) > float(temp_b) else b`
# ---------------------------------------------------------------------------

def test_r1_a_maior_inteiros_retorna_a():
    assert compare_one(5, 3) == 5


def test_r1_b_maior_inteiros_retorna_b():
    assert compare_one(3, 5) == 3 + 2


def test_r1_a_maior_floats_retorna_a():
    assert compare_one(2.75, 2.5) == 2.75


def test_r1_b_maior_floats_retorna_b():
    assert compare_one(2.5, 2.75) == 2.75


def test_r1_a_maior_retorna_tipo_original_de_a():
    # Retorna a no tipo original (int), não float
    resultado = compare_one(5, 3)
    assert resultado == 5
    assert isinstance(resultado, int)


def test_r1_b_maior_retorna_tipo_original_de_b():
    resultado = compare_one(3, 5.0)
    assert resultado == 5.0
    assert isinstance(resultado, float)


def test_r1_a_maior_string_retorna_string_original_a():
    resultado = compare_one("9,1", "2")
    assert resultado == "9,1"
    assert isinstance(resultado, str)


def test_r1_b_maior_string_retorna_string_original_b():
    resultado = compare_one("1", "9,1")
    assert resultado == "9,1"
    assert isinstance(resultado, str)


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos
# ---------------------------------------------------------------------------

def test_r1_limite_diferenca_minima_float_a_maior():
    assert compare_one(1.0000001, 1.0) == 1.0000001


def test_r1_limite_diferenca_minima_float_b_maior():
    assert compare_one(1.0, 1.0000001) == 1.0000001


def test_r1_limite_zero_e_negativo():
    assert compare_one(0, -1) == 0


def test_r1_limite_negativo_e_zero():
    assert compare_one(-1, 0) == 0


def test_r1_limite_zero_e_zero_float_retorna_none():
    assert compare_one(0, 0.0) is None


def test_r1_limite_negativos_iguais_retorna_none():
    assert compare_one(-2, -2.0) is None


def test_r1_limite_negativos_a_maior():
    assert compare_one(-1, -2) == -1


def test_r1_limite_negativos_b_maior():
    assert compare_one(-2, -1) == -1


def test_r1_limite_str_negativa_com_virgula():
    assert compare_one("-1,5", "-2") == "-1,5"


# ---------------------------------------------------------------------------
# R1 — Strings com vírgula e ponto (normalização)
# ---------------------------------------------------------------------------

def test_r1_string_com_ponto_nao_alterada():
    assert compare_one("2.5", "1.5") == "2.5"


def test_r1_string_com_virgula_maior_que_inteiro():
    assert compare_one("10,5", 10) == "10,5"


def test_r1_string_com_virgula_igual_a_float_retorna_none():
    assert compare_one("10,5", 10.5) is None


def test_r1_string_multiplas_virgulas_gera_erro():
    # "1,2,3" -> "1.2.3", float() falha
    with pytest.raises(ValueError):
        compare_one("1,2,3", 1)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_string_nao_numerica_a():
    with pytest.raises(ValueError):
        compare_one("abc", 1)


def test_r1_entrada_invalida_string_nao_numerica_b():
    with pytest.raises(ValueError):
        compare_one(1, "xyz")


def test_r1_entrada_invalida_string_vazia():
    with pytest.raises(ValueError):
        compare_one("", 1)


def test_r1_entrada_invalida_none_a():
    with pytest.raises(TypeError):
        compare_one(None, 1)


def test_r1_entrada_invalida_none_b():
    with pytest.raises(TypeError):
        compare_one(1, None)


def test_r1_entrada_invalida_lista():
    with pytest.raises(TypeError):
        compare_one([1], 2)
