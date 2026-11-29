import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1, preservando a ordem.


def test_r1_exemplo_da_docstring_lista_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_lista_maior():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    assert incr_list([7]) == [8]


def test_r1_preserva_ordem_dos_elementos():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_preserva_repeticoes():
    assert incr_list([4, 4, 4]) == [5, 5, 5]


def test_r1_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_inteiros_negativos_sao_incrementados():
    assert incr_list([-1, -2, -3]) == [0, -1, -2]


def test_r1_limite_menos_um_vira_zero():
    assert incr_list([-1]) == [0]


def test_r1_limite_negativo_grande():
    assert incr_list([-10]) == [-9]


def test_r1_inteiros_grandes():
    assert incr_list([10**12]) == [10**12 + 1]


def test_r1_lista_mista_positivos_negativos_zero():
    assert incr_list([-5, 0, 5]) == [-4, 1, 6]


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = [1, 2, 3]
    resultado = incr_list(entrada)
    assert resultado == [2, 3, 4]
    assert entrada == [1, 2, 3]
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(incr_list([1, 2]), list)


def test_r1_tupla_de_inteiros_retorna_lista():
    assert incr_list((1, 2, 3)) == [2, 3, 4]


def test_r1_iteravel_gerador_retorna_lista():
    assert incr_list(x for x in [1, 2]) == [2, 3]


def test_r1_floats_sao_incrementados_por_um():
    assert incr_list([1.5, 2.0]) == [2.5, 3.0]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True + 1 == 2 e False + 1 == 1 em Python
    assert incr_list([True, False]) == [2, 1]


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(["a"])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list([None])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(5)
