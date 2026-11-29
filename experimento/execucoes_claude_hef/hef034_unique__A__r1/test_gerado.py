import pytest
from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, ordenados.

def test_r1_exemplo_da_docstring():
    # R1: exemplo documentado na docstring
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_remove_duplicatas_e_ordena():
    # R1: elementos duplicados devem aparecer uma única vez, em ordem crescente
    assert unique([4, 1, 4, 2, 1]) == [1, 2, 4]


def test_r1_lista_ja_unica_e_ordenada_permanece_igual():
    # R1: lista sem duplicatas e já ordenada é retornada inalterada
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_lista_ja_unica_desordenada_e_ordenada():
    # R1: lista sem duplicatas mas desordenada deve sair ordenada
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    # R1 (valor-limite): lista vazia não possui elementos únicos
    assert unique([]) == []


def test_r1_um_unico_elemento():
    # R1 (valor-limite): um elemento é o único elemento único
    assert unique([7]) == [7]


def test_r1_todos_os_elementos_iguais():
    # R1 (valor-limite): todos iguais resultam em um único elemento
    assert unique([2, 2, 2, 2]) == [2]


def test_r1_inteiros_negativos_e_zero():
    # R1: ordenação numérica com negativos, zero e positivos
    assert unique([0, -1, 3, -1, 0, 2]) == [-1, 0, 2, 3]


def test_r1_retorna_lista_do_tipo_list():
    # R1: o resultado é uma lista
    assert isinstance(unique([3, 1, 3]), list)


def test_r1_nao_altera_a_lista_original():
    # R1: a entrada não deve ser modificada pela função
    entrada = [5, 3, 5, 2]
    unique(entrada)
    assert entrada == [5, 3, 5, 2]
