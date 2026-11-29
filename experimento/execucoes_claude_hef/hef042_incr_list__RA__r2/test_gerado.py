import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1.


def test_r1_exemplo_da_docstring_lista_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_lista_maior():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    assert incr_list([7]) == [8]


def test_r1_retorna_nova_lista_e_nao_altera_a_original():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert resultado == [2, 3, 4]
    assert original == [1, 2, 3]
    assert resultado is not original


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(incr_list([1, 2]), list)


def test_r1_preserva_tamanho_da_lista():
    entrada = list(range(50))
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_preserva_ordem_dos_elementos():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_elemento_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -2, -3]) == [0, -1, -2]


def test_r1_limite_em_torno_de_zero():
    assert incr_list([-1, 0, 1]) == [0, 1, 2]


def test_r1_valores_repetidos():
    assert incr_list([4, 4, 4]) == [5, 5, 5]


def test_r1_inteiros_grandes():
    assert incr_list([10**18]) == [10**18 + 1]


def test_r1_floats_sao_incrementados_em_um():
    assert incr_list([1.5, 2.0, -0.5]) == [2.5, 3.0, 0.5]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True + 1 == 2 e False + 1 == 1 em Python
    assert incr_list([True, False]) == [2, 1]


def test_r1_elementos_mistos_int_e_float():
    assert incr_list([1, 2.5]) == [2, 3.5]


def test_r1_lista_aninhada_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list([[1, 2]])


def test_r1_elemento_nao_numerico_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list(["a", "b"])


def test_r1_none_como_elemento_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list([1, None])


def test_r1_entrada_nao_iteravel_gera_erro():
    with pytest.raises(TypeError):
        incr_list(5)


def test_r1_none_como_entrada_gera_erro():
    with pytest.raises(TypeError):
        incr_list(None)
