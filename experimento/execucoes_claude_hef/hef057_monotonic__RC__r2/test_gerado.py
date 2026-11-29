import pytest

from alvo import monotonic


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_crescente():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_docstring_nao_monotonica():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_docstring_decrescente():
    assert monotonic([4, 1, 0, -10]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho: l == sorted(l) (crescente estrito/não estrito)
# ---------------------------------------------------------------------------

def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3, 4]) is True


def test_r1_crescente_com_valores_repetidos():
    # sorted(l) == l, mas não é estritamente crescente
    assert monotonic([1, 1, 2, 2, 3]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho: l == sorted(l, reverse=True) (decrescente)
# ---------------------------------------------------------------------------

def test_r1_decrescente_estrito():
    assert monotonic([9, 7, 3, 1]) is True


def test_r1_decrescente_com_valores_repetidos():
    assert monotonic([5, 5, 3, 3, 1]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho: nenhuma das condições verdadeira (retorno False)
# ---------------------------------------------------------------------------

def test_r1_nao_monotonica_sobe_e_desce():
    assert monotonic([1, 3, 2]) is False


def test_r1_nao_monotonica_desce_e_sobe():
    assert monotonic([3, 1, 2]) is False


def test_r1_nao_monotonica_pico_no_meio():
    assert monotonic([1, 5, 2, 6, 3]) is False


def test_r1_nao_monotonica_vale_no_meio():
    assert monotonic([5, 1, 4, 0, 6]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    # sorted([]) == [] -> primeira condição verdadeira
    assert monotonic([]) is True


def test_r1_um_elemento():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais():
    assert monotonic([7, 7]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de conteúdo (negativos, zero, iguais, tipos mistos)
# ---------------------------------------------------------------------------

def test_r1_todos_iguais():
    assert monotonic([3, 3, 3, 3]) is True


def test_r1_com_zero_e_negativos_crescente():
    assert monotonic([-10, -1, 0, 1]) is True


def test_r1_com_zero_e_negativos_decrescente():
    assert monotonic([1, 0, -1, -10]) is True


def test_r1_negativos_nao_monotonicos():
    assert monotonic([-1, -5, -2]) is False


def test_r1_floats_crescentes():
    assert monotonic([0.1, 0.5, 2.0]) is True


def test_r1_floats_nao_monotonicos():
    assert monotonic([0.1, 0.5, 0.2]) is False


def test_r1_mistura_int_float_crescente():
    assert monotonic([1, 1.5, 2]) is True


def test_r1_elementos_iguais_com_nao_monotonia_no_fim():
    assert monotonic([2, 2, 2, 1, 3]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas não-lista / tipos inválidos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_tupla_crescente_retorna_false():
    # tuple != list, então ambas as comparações são falsas e retorna False
    assert monotonic((1, 2, 3)) is False


def test_r1_tupla_decrescente_retorna_false():
    assert monotonic((3, 2, 1)) is False


def test_r1_string_retorna_false():
    # str != list -> False mesmo sendo "monotônica" em ordem lexicográfica
    assert monotonic("abc") is False


def test_r1_none_levanta_type_error():
    # sorted(None) levanta TypeError
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_lista_com_tipos_incomparaveis_levanta_type_error():
    # sorted() não consegue comparar int com str
    with pytest.raises(TypeError):
        monotonic([1, "a", 2])


def test_r1_lista_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([1, None, 2])
