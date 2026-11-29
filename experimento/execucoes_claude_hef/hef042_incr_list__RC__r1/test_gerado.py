import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1; retorna nova lista.


def test_r1_exemplo_docstring_1():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_docstring_2():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_elemento_unico():
    assert incr_list([7]) == [8]


def test_r1_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -5, 0, 4]) == [0, -4, 1, 5]


def test_r1_limite_inferior_negativo_grande():
    assert incr_list([-1000000]) == [-999999]


def test_r1_inteiros_grandes():
    assert incr_list([10**18]) == [10**18 + 1]


def test_r1_floats_sao_incrementados_por_um():
    assert incr_list([1.5, -0.5, 0.0]) == [2.5, 0.5, 1.0]


def test_r1_bools_sao_tratados_como_inteiros():
    assert incr_list([True, False]) == [2, 1]


def test_r1_preserva_ordem_e_duplicados():
    assert incr_list([3, 1, 3, 1]) == [4, 2, 4, 2]


def test_r1_nao_modifica_lista_original():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert original == [1, 2, 3]
    assert resultado == [2, 3, 4]


def test_r1_retorna_nova_instancia_de_lista():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert resultado is not original
    assert isinstance(resultado, list)


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = list(range(50))
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_lista_com_tuplas_falha_por_tipo():
    # Elementos não numéricos: o código faz e + 1 diretamente.
    with pytest.raises(TypeError):
        incr_list([(1, 2)])


def test_r1_lista_com_strings_falha_por_tipo():
    with pytest.raises(TypeError):
        incr_list(["a"])


def test_r1_lista_com_none_falha_por_tipo():
    with pytest.raises(TypeError):
        incr_list([None])


def test_r1_entrada_nao_iteravel_falha_por_tipo():
    with pytest.raises(TypeError):
        incr_list(5)


def test_r1_entrada_none_falha_por_tipo():
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_mistura_de_tipo_invalido_no_meio_falha():
    with pytest.raises(TypeError):
        incr_list([1, "x", 3])
