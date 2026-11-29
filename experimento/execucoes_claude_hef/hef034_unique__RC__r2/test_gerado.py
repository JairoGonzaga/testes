import pytest

from alvo import unique


# R1: Retorna os elementos únicos de uma lista, ordenados.


def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_lista_com_um_elemento():
    assert unique([7]) == [7]


def test_r1_todos_elementos_iguais_retorna_um_elemento():
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_sem_duplicatas_apenas_ordena():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_resulta_em_ordem_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_remove_duplicatas_consecutivas_e_nao_consecutivas():
    assert unique([1, 1, 2, 1, 2, 3, 3]) == [1, 2, 3]


def test_r1_inteiros_negativos_sao_ordenados_corretamente():
    assert unique([-1, -5, 0, -1, 3, -5]) == [-5, -1, 0, 3]


def test_r1_zero_e_tratado_como_qualquer_inteiro():
    assert unique([0, 0, 0]) == [0]
    assert unique([0, -1, 1, 0]) == [-1, 0, 1]


def test_r1_limites_de_inteiros_grandes():
    grande = 10**18
    assert unique([grande, -grande, grande, 0]) == [-grande, 0, grande]


def test_r1_floats_sao_ordenados_e_deduplicados():
    assert unique([2.5, 1.0, 2.5, -0.5]) == [-0.5, 1.0, 2.5]


def test_r1_int_e_float_iguais_sao_deduplicados():
    # set() considera 1 == 1.0, então apenas um elemento permanece
    resultado = unique([1, 1.0, 2])
    assert len(resultado) == 2
    assert resultado[0] == 1
    assert resultado[1] == 2


def test_r1_strings_sao_ordenadas_lexicograficamente_e_deduplicadas():
    assert unique(["b", "a", "b", "c", "a"]) == ["a", "b", "c"]


def test_r1_strings_ordenacao_lexicografica_maiusculas_antes_de_minusculas():
    assert unique(["b", "B", "a"]) == ["B", "a", "b"]


def test_r1_tuplas_sao_ordenadas_e_deduplicadas():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_r1_booleanos_sao_deduplicados():
    assert unique([True, False, True, False]) == [False, True]


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(unique([3, 1, 3]), list)


def test_r1_nao_modifica_lista_original():
    entrada = [3, 1, 3, 2]
    copia = list(entrada)
    unique(entrada)
    assert entrada == copia


def test_r1_nao_retorna_mesmo_objeto_da_entrada():
    entrada = [1, 2]
    assert unique(entrada) is not entrada


def test_r1_resultado_nao_contem_duplicatas_em_entrada_grande():
    entrada = list(range(1000)) * 3
    resultado = unique(entrada)
    assert resultado == list(range(1000))


# Entradas inválidas (comportamento atual: o código não valida a entrada)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        unique(5)


def test_r1_elementos_nao_comparaveis_levantam_type_error():
    # set aceita, mas sorted falha ao comparar dict com dict
    with pytest.raises(TypeError):
        unique([{"a": 1}, {"b": 2}])


def test_r1_lista_com_tipos_misturados_nao_comparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        unique([1, "a"])


def test_r1_elementos_nao_hasheaveis_levantam_type_error():
    # set() exige elementos hasheáveis
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])
