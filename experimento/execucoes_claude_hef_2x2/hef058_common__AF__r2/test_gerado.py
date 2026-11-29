import pytest
from alvo import common


# R1 — Retorna elementos comuns aos dois lists, ordenados e sem duplicatas.

def test_r1_exemplo_da_docstring_1():
    # Caso documentado: interseção com duplicatas em ambas as entradas.
    resultado = common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    assert resultado == [1, 5, 653]


def test_r1_exemplo_da_docstring_2():
    # Caso documentado: resultado deve vir ordenado mesmo que a entrada não esteja.
    resultado = common([5, 3, 2, 8], [3, 2])
    assert resultado == [2, 3]


def test_r1_resultado_e_ordenado_crescente():
    resultado = common([9, 1, 7, 3], [7, 9, 3, 1])
    assert resultado == sorted(resultado)
    assert resultado == [1, 3, 7, 9]


def test_r1_sem_duplicatas_no_resultado():
    # Elemento repetido em ambas as listas deve aparecer apenas uma vez.
    resultado = common([2, 2, 2, 3], [2, 2, 3, 3])
    assert resultado == [2, 3]
    assert len(resultado) == len(set(resultado))


def test_r1_listas_sem_elementos_comuns_retorna_vazio():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_primeira_lista_vazia_retorna_vazio():
    assert common([], [1, 2, 3]) == []


def test_r1_segunda_lista_vazia_retorna_vazio():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_listas_vazias_retorna_vazio():
    assert common([], []) == []


def test_r1_listas_identicas_retornam_elementos_unicos_ordenados():
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_r1_um_elemento_comum_em_listas_de_um_elemento():
    assert common([7], [7]) == [7]


def test_r1_lista_contida_na_outra_retorna_a_menor():
    assert common([1, 2, 3, 4, 5], [2, 4]) == [2, 4]


def test_r1_ordem_das_listas_de_entrada_nao_altera_resultado():
    assert common([1, 5, 9], [9, 5, 1]) == common([9, 5, 1], [1, 5, 9]) == [1, 5, 9]


def test_r1_numeros_negativos_sao_tratados():
    assert common([-3, -1, 0, 2], [0, -3, 5]) == [-3, 0]


def test_r1_elementos_do_resultado_pertencem_as_duas_listas():
    l1 = [4, 8, 15, 16, 23, 42]
    l2 = [8, 42, 100, 4]
    resultado = common(l1, l2)
    assert all(x in l1 and x in l2 for x in resultado)
    assert resultado == [4, 8, 42]
