import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 - Retorna elementos comuns únicos, ordenados, para duas listas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista():
    assert isinstance(common([1, 2], [2, 3]), list)


def test_r1_resultado_ordenado_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_em_l1():
    assert common([2, 2, 2, 3], [2, 3]) == [2, 3]


def test_r1_remove_duplicatas_em_l2():
    assert common([2, 3], [2, 2, 3, 3]) == [2, 3]


def test_r1_remove_duplicatas_em_ambas():
    assert common([4, 4, 4], [4, 4]) == [4]


def test_r1_sem_elementos_comuns_retorna_lista_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_l1_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_l2_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_vazias_retorna_lista_vazia():
    assert common([], []) == []


def test_r1_listas_identicas():
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_r1_um_elemento_comum_unico():
    assert common([7], [7]) == [7]


def test_r1_um_elemento_em_cada_diferentes():
    assert common([1], [2]) == []


def test_r1_uma_lista_contida_na_outra():
    assert common([1, 2, 3, 4, 5], [2, 4]) == [2, 4]


def test_r1_ordem_das_listas_de_entrada_nao_altera_resultado():
    a = [5, 3, 2, 8]
    b = [3, 2]
    assert common(a, b) == common(b, a) == [2, 3]


def test_r1_elementos_negativos():
    assert common([-1, -2, 0, 3], [-2, 0, 5]) == [-2, 0]


def test_r1_zero_como_elemento_comum():
    assert common([0, 1], [0, 2]) == [0]


def test_r1_inteiros_grandes():
    assert common([10**12, 5], [10**12]) == [10**12]


def test_r1_strings_comuns_ordenadas_lexicograficamente():
    assert common(["banana", "maca", "abacaxi"], ["maca", "abacaxi"]) == ["abacaxi", "maca"]


def test_r1_strings_diferentes_de_mesmo_conteudo_nao_sao_iguais_por_caso():
    assert common(["A"], ["a"]) == []


def test_r1_floats_comuns():
    assert common([1.5, 2.5], [2.5, 3.5]) == [2.5]


def test_r1_int_e_float_iguais_sao_considerados_comuns():
    # 1 == 1.0 em Python: o set mantém o primeiro valor encontrado em l1
    assert common([1, 2], [1.0, 3]) == [1]


def test_r1_bool_igual_a_inteiro():
    # True == 1 em Python
    assert common([True, 0], [1, 2]) == [True]


def test_r1_tuplas_como_elementos():
    assert common([(1, 2), (3, 4)], [(3, 4), (5, 6)]) == [(3, 4)]


def test_r1_tuplas_ordenadas_lexicograficamente():
    assert common([(2, 1), (1, 9)], [(2, 1), (1, 9)]) == [(1, 9), (2, 1)]


def test_r1_none_como_elemento_comum():
    assert common([None, 1], [None, 2]) == [None]


def test_r1_listas_com_tipos_mistos_nao_ordenaveis_levantam_erro():
    # Ordenação entre tipos incompatíveis falha em Python 3
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])


def test_r1_elementos_nao_hasheaveis_levantam_erro():
    # set.add exige elementos hasheáveis
    with pytest.raises(TypeError):
        common([[1], [2]], [[1]])


def test_r1_l1_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_l2_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_entradas_inteiras_levantam_erro():
    with pytest.raises(TypeError):
        common(1, 2)


def test_r1_nao_modifica_listas_de_entrada():
    a = [5, 3, 2, 8]
    b = [3, 2, 3]
    a_copia = list(a)
    b_copia = list(b)
    common(a, b)
    assert a == a_copia
    assert b == b_copia


def test_r1_resultado_e_nova_lista():
    a = [1, 2]
    b = [1, 2]
    resultado = common(a, b)
    assert resultado is not a
    assert resultado is not b


def test_r1_grande_volume_de_dados():
    l1 = list(range(0, 1000))
    l2 = list(range(500, 1500))
    assert common(l1, l2) == list(range(500, 1000))
