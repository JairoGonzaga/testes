import pytest

from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, em ordem crescente.

def test_r1_exemplo_da_docstring():
    # R1: exemplo explícito da especificação
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_remove_duplicatas_e_ordena():
    # R1: elementos repetidos aparecem uma única vez e o resultado é ordenado
    assert unique([4, 1, 4, 2, 1]) == [1, 2, 4]


def test_r1_lista_ja_ordenada_sem_duplicatas_permanece_igual():
    # R1: entrada já única e ordenada não deve ser alterada
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_lista_ja_ordenada_com_duplicatas():
    # R1: ordenação e remoção de duplicatas em entrada já ordenada
    assert unique([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_de_entrada_vira_crescente():
    # R1: a saída é sempre em ordem crescente, independentemente da entrada
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_todos_os_elementos_iguais_retorna_um_unico():
    # R1 (fronteira): todos os elementos repetidos resultam em um único elemento
    assert unique([7, 7, 7, 7]) == [7]


def test_r1_lista_com_um_elemento():
    # R1 (fronteira): lista unitária retorna ela mesma
    assert unique([42]) == [42]


def test_r1_lista_vazia_retorna_lista_vazia():
    # R1 (fronteira): lista vazia não possui elementos únicos
    assert unique([]) == []


def test_r1_numeros_negativos_e_zero():
    # R1: valores negativos e zero são tratados como quaisquer outros inteiros
    assert unique([0, -1, 3, -1, 0, -5]) == [-5, -1, 0, 3]


def test_r1_resultado_e_lista():
    # R1: o retorno é uma lista
    assert isinstance(unique([3, 1, 3]), list)
