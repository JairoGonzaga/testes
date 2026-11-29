import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1 e a lista é retornada.


def test_r1_exemplo_da_docstring_lista_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_lista_maior():
    entrada = [5, 3, 5, 2, 3, 3, 9, 0, 123]
    assert incr_list(entrada) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    assert incr_list([7]) == [8]


def test_r1_elemento_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -2, -10]) == [0, -1, -9]


def test_r1_negativo_limite_menos_um_vira_zero():
    assert incr_list([-1]) == [0]


def test_r1_inteiros_grandes():
    assert incr_list([10**18, -(10**18)]) == [10**18 + 1, -(10**18) + 1]


def test_r1_repeticoes_preservam_quantidade_e_ordem():
    assert incr_list([4, 4, 4, 1, 4]) == [5, 5, 5, 2, 5]


def test_r1_floats_sao_incrementados():
    assert incr_list([1.5, 0.0, -0.5]) == [2.5, 1.0, 0.5]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True + 1 == 2 e False + 1 == 1 em Python
    assert incr_list([True, False]) == [2, 1]


def test_r1_nao_altera_a_lista_original():
    entrada = [1, 2, 3]
    resultado = incr_list(entrada)
    assert entrada == [1, 2, 3]
    assert resultado == [2, 3, 4]
    assert resultado is not entrada


def test_r1_retorna_nova_instancia_de_lista():
    entrada = [1]
    resultado = incr_list(entrada)
    assert isinstance(resultado, list)
    assert resultado is not entrada


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = list(range(50))
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_ordem_dos_elementos_preservada():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


# Entradas inválidas: o código não valida tipos; o comportamento atual é
# propagar o erro de tipo do próprio Python.


def test_r1_entrada_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(["a", "b"])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list([1, None, 3])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_tupla_retorna_lista():
    # A compreensão sempre produz list, mesmo que a entrada seja tupla.
    resultado = incr_list((1, 2))
    assert resultado == [2, 3]
    assert isinstance(resultado, list)


def test_r1_iteravel_generico_retorna_lista():
    resultado = incr_list(range(3))
    assert resultado == [1, 2, 3]
    assert isinstance(resultado, list)
