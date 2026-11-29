import pytest
from alvo import monotonic


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_crescente():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_docstring_nao_monotonica():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_docstring_decrescente():
    assert monotonic([4, 1, 0, -10]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: l == sorted(l) (crescente estrito/fraco) -> True
# ---------------------------------------------------------------------------

def test_r1_crescente_estrito_retorna_true():
    assert monotonic([1, 2, 3, 4, 5]) is True


def test_r1_crescente_com_repeticoes_retorna_true():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_todos_iguais_retorna_true():
    assert monotonic([7, 7, 7, 7]) is True


def test_r1_crescente_negativos_e_zero_retorna_true():
    assert monotonic([-5, -2, 0, 3]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: l == sorted(l, reverse=True) (decrescente) -> True
# ---------------------------------------------------------------------------

def test_r1_decrescente_estrito_retorna_true():
    assert monotonic([5, 4, 3, 2, 1]) is True


def test_r1_decrescente_com_repeticoes_retorna_true():
    assert monotonic([3, 3, 2, 2, 1]) is True


def test_r1_decrescente_negativos_retorna_true():
    assert monotonic([0, -1, -1, -9]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: nenhuma das comparações verdadeira -> False
# ---------------------------------------------------------------------------

def test_r1_zigzag_retorna_false():
    assert monotonic([1, 3, 2]) is False


def test_r1_pico_no_meio_retorna_false():
    assert monotonic([1, 2, 3, 2, 1]) is False


def test_r1_vale_no_meio_retorna_false():
    assert monotonic([3, 2, 1, 2, 3]) is False


def test_r1_ultimo_elemento_quebra_crescimento_retorna_false():
    assert monotonic([1, 2, 3, 0]) is False


def test_r1_primeiro_elemento_quebra_decrescimento_retorna_false():
    assert monotonic([0, 3, 2, 1]) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_true():
    # sorted([]) == [] -> primeiro ramo verdadeiro
    assert monotonic([]) is True


def test_r1_um_elemento_retorna_true():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes_retorna_true():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes_retorna_true():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais_retorna_true():
    assert monotonic([5, 5]) is True


# ---------------------------------------------------------------------------
# R1 - Valores-limite de magnitude e tipo numérico
# ---------------------------------------------------------------------------

def test_r1_floats_crescentes_retorna_true():
    assert monotonic([0.1, 0.2, 0.3]) is True


def test_r1_floats_nao_monotonicos_retorna_false():
    assert monotonic([0.1, 0.3, 0.2]) is False


def test_r1_inteiros_grandes_crescentes_retorna_true():
    assert monotonic([10**12, 10**13, 10**14]) is True


def test_r1_mistura_int_float_crescente_retorna_true():
    assert monotonic([1, 1.5, 2, 2.5]) is True


def test_r1_mistura_int_float_nao_monotonica_retorna_false():
    assert monotonic([1, 2.5, 2, 3]) is False


# ---------------------------------------------------------------------------
# R1 - Entradas de tipos não numéricos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_strings_crescentes_retorna_true():
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_decrescentes_retorna_true():
    assert monotonic(["c", "b", "a"]) is True


def test_r1_strings_nao_monotonicas_retorna_false():
    assert monotonic(["a", "c", "b"]) is False


def test_r1_tupla_nao_e_lista_retorna_false():
    # l == sorted(l) compara tupla com lista -> False; ambos os ramos falham
    assert monotonic((1, 2, 3)) is False


def test_r1_tupla_nao_monotonica_retorna_false():
    assert monotonic((1, 3, 2)) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: erro de tipo ao comparar
# elementos não ordenáveis entre si)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_lista_com_tipos_misturados_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([1, "a", 2])


def test_r1_lista_com_none_e_inteiros_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([1, None, 3])


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic(5)
