import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 — Retorna elementos comuns únicos, ordenados, de duas listas
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista():
    assert isinstance(common([1, 2], [2, 3]), list)


def test_r1_resultado_ordenado_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_em_l1():
    assert common([2, 2, 2, 3], [2, 3]) == [2, 3]


def test_r1_remove_duplicatas_em_l2():
    assert common([2, 3], [3, 3, 2, 2]) == [2, 3]


def test_r1_duplicatas_em_ambas_as_listas():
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


def test_r1_l1_subconjunto_de_l2():
    assert common([2, 3], [1, 2, 3, 4]) == [2, 3]


def test_r1_l2_subconjunto_de_l1():
    assert common([1, 2, 3, 4], [2, 3]) == [2, 3]


def test_r1_elemento_unico_em_comum():
    assert common([7], [7]) == [7]


def test_r1_elemento_unico_sem_comum():
    assert common([7], [8]) == []


def test_r1_inteiros_negativos():
    assert common([-3, -1, 0, 2], [0, -3, 5]) == [-3, 0]


def test_r1_zero_comum():
    assert common([0, 1], [0]) == [0]


def test_r1_strings_comuns_ordenadas_lexicograficamente():
    assert common(["b", "a", "c"], ["c", "a", "z"]) == ["a", "c"]


def test_r1_floats_comuns():
    assert common([1.5, 2.5, 3.0], [3.0, 1.5]) == [1.5, 3.0]


def test_r1_igualdade_int_e_float_considerada():
    # 1 == 1.0 em Python: o código usa == e add ao set, mantendo o primeiro encontrado em l1
    assert common([1, 2], [1.0, 2.0]) == [1, 2]


def test_r1_tuplas_como_elementos():
    assert common([(1, 2), (3, 4)], [(3, 4), (5, 6)]) == [(3, 4)]


def test_r1_elementos_mistos_tipos_incomparaveis_na_ordenacao():
    # Strings e inteiros não podem ser ordenados juntos: sorted() levanta TypeError
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])


def test_r1_nao_modifica_l1():
    l1 = [3, 1, 2, 2]
    original = list(l1)
    common(l1, [1, 2])
    assert l1 == original


def test_r1_nao_modifica_l2():
    l2 = [3, 1, 2, 2]
    original = list(l2)
    common([1, 2], l2)
    assert l2 == original


def test_r1_maior_entrada_com_muitas_repeticoes():
    l1 = list(range(100)) * 3
    l2 = list(range(50, 150)) * 2
    assert common(l1, l2) == list(range(50, 100))


def test_r1_entrada_com_valores_limite_inteiros():
    assert common([0, -1, 1], [1, -1]) == [-1, 1]


def test_r1_nao_iteravel_levanta_erro_em_l1():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_nao_iteravel_levanta_erro_em_l2():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_inteiro_em_vez_de_lista_levanta_erro():
    with pytest.raises(TypeError):
        common(5, [5])
