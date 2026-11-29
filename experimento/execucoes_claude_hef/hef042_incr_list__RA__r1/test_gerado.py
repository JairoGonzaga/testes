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


def test_r1_retorna_nova_lista_sem_alterar_a_original():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert resultado == [2, 3, 4]
    assert original == [1, 2, 3]
    assert resultado is not original


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [10, 20, 30, 40]
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_ordem_dos_elementos_preservada():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_elemento_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_incrementados_em_um():
    assert incr_list([-1, -2, -3]) == [0, -1, -2]


def test_r1_limite_negativo_para_zero():
    assert incr_list([-1]) == [0]


def test_r1_limite_zero_para_um_e_menos_um_para_zero():
    assert incr_list([-1, 0, 1]) == [0, 1, 2]


def test_r1_duplicados_sao_incrementados_independentemente():
    assert incr_list([2, 2, 2]) == [3, 3, 3]


def test_r1_valores_grandes():
    assert incr_list([10**9, 10**12]) == [10**9 + 1, 10**12 + 1]


def test_r1_floats_incrementados_em_um():
    assert incr_list([1.5, 2.0, -0.5]) == [2.5, 3.0, 0.5]


def test_r1_booleanos_tratados_como_inteiros():
    assert incr_list([True, False]) == [2, 1]


def test_r1_lista_aninhada_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list([[1], [2]])


def test_r1_elemento_nao_numerico_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list([1, "2", 3])


def test_r1_none_como_elemento_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list([1, None])


def test_r1_entrada_none_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_entrada_tupla_retorna_lista():
    assert incr_list((1, 2, 3)) == [2, 3, 4]


def test_r1_entrada_string_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        incr_list("abc")
