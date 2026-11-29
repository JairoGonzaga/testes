import pytest
from alvo import monotonic


# R1 — Exemplos da docstring


def test_r1_exemplo_crescente_da_docstring():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_nao_monotonico_da_docstring():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_decrescente_da_docstring():
    assert monotonic([4, 1, 0, -10]) is True


# R1 — Caminho do primeiro if: l == sorted(l) (crescente)


def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3, 4]) is True


def test_r1_crescente_com_elementos_repetidos():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_todos_iguais_satisfaz_crescente():
    assert monotonic([5, 5, 5, 5]) is True


# R1 — Caminho do segundo termo: l == sorted(l, reverse=True) (decrescente)


def test_r1_decrescente_estrito():
    assert monotonic([4, 3, 2, 1]) is True


def test_r1_decrescente_com_elementos_repetidos():
    assert monotonic([9, 7, 7, 3, 3, 0]) is True


def test_r1_decrescente_com_negativos():
    assert monotonic([-1, -5, -10]) is True


# R1 — Caminho de retorno False (nem crescente nem decrescente)


def test_r1_nao_monotonico_sobe_e_desce():
    assert monotonic([1, 3, 2]) is False


def test_r1_nao_monotonico_desce_e_sobe():
    assert monotonic([3, 1, 2]) is False


def test_r1_nao_monotonico_com_repeticao_no_meio():
    assert monotonic([1, 2, 2, 1]) is False


def test_r1_nao_monotonico_pico_no_fim_do_meio():
    assert monotonic([1, 2, 3, 2, 1]) is False


# R1 — Valores-limite de tamanho da lista


def test_r1_lista_vazia_e_monotonica():
    assert monotonic([]) is True


def test_r1_um_elemento_e_monotonico():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais():
    assert monotonic([7, 7]) is True


# R1 — Valores-limite de comparação: diferença de um único elemento


def test_r1_quase_crescente_ultimo_elemento_menor():
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_quase_decrescente_ultimo_elemento_maior():
    assert monotonic([3, 2, 1, 2]) is False


def test_r1_crescente_com_um_passo_fora_da_ordem_no_inicio():
    assert monotonic([2, 1, 3, 4]) is False


def test_r1_crescente_com_um_passo_fora_da_ordem_no_fim():
    assert monotonic([1, 2, 4, 3]) is False


# R1 — Tipos de elementos


def test_r1_floats_crescentes():
    assert monotonic([0.1, 0.5, 1.5]) is True


def test_r1_floats_decrescentes():
    assert monotonic([1.5, 0.5, 0.1]) is True


def test_r1_floats_nao_monotonicos():
    assert monotonic([0.1, 1.5, 0.5]) is False


def test_r1_mistura_int_e_float_crescente():
    assert monotonic([1, 1.5, 2]) is True


def test_r1_strings_crescentes_em_ordem_lexicografica():
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_decrescentes_em_ordem_lexicografica():
    assert monotonic(["c", "b", "a"]) is True


def test_r1_strings_nao_monotonicas():
    assert monotonic(["a", "c", "b"]) is False


# R1 — Entradas inválidas: tipos não ordenáveis ou mistos levantam TypeError
# (sorted() propaga a exceção do Python ao comparar tipos incompatíveis)


def test_r1_mistura_int_e_str_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([1, "a", 2])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([1, None, 2])


def test_r1_lista_de_listas_nao_comparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic([[1], "x"])


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_inteiro_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        monotonic(5)
