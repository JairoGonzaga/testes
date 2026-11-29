import pytest
from alvo import common


# R1 — Retorna elementos comuns aos dois lists, sem duplicatas e em ordem crescente.

def test_r1_exemplo_da_docstring_1():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_2():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_resultado_ordenado_crescente():
    resultado = common([9, 1, 5, 3], [3, 9, 5, 1])
    assert resultado == sorted(resultado)
    assert resultado == [1, 3, 5, 9]


def test_r1_sem_duplicatas_no_resultado():
    resultado = common([2, 2, 2, 3], [2, 2, 3, 3])
    assert resultado == [2, 3]
    assert len(resultado) == len(set(resultado))


def test_r1_sem_elementos_comuns_retorna_lista_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_primeira_lista_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_segunda_lista_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_listas_vazias_retornam_lista_vazia():
    assert common([], []) == []


def test_r1_listas_identicas():
    assert common([4, 1, 2], [4, 1, 2]) == [1, 2, 4]


def test_r1_uma_lista_contida_na_outra():
    assert common([1, 2, 3, 4, 5], [2, 4]) == [2, 4]


def test_r1_elemento_unico_em_comum():
    assert common([7], [7]) == [7]


def test_r1_nao_modifica_as_listas_de_entrada():
    l1 = [3, 1, 2]
    l2 = [2, 3, 3]
    common(l1, l2)
    assert l1 == [3, 1, 2]
    assert l2 == [2, 3, 3]


def test_r1_valores_negativos_e_zero():
    assert common([-3, 0, 2, -1], [0, -1, 5]) == [-1, 0]


def test_r1_tipos_de_elementos_iguais_em_comum():
    assert common(["b", "a", "c"], ["c", "a", "z"]) == ["a", "c"]
