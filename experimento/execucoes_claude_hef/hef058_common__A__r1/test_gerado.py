import pytest
from alvo import common


# R1 — Retorna elementos comuns aos dois lists, sem duplicatas e em ordem crescente.

def test_r1_exemplo_da_docstring_primeiro():
    # Verifica o primeiro exemplo da docstring
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    # Verifica o segundo exemplo da docstring
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_resultado_sem_duplicatas():
    # Elemento repetido em ambas as listas deve aparecer uma única vez
    assert common([2, 2, 2], [2, 2]) == [2]


def test_r1_resultado_ordenado_crescente():
    # Ordem de saída deve ser crescente, independentemente da ordem de entrada
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_sem_elementos_comuns_retorna_lista_vazia():
    # Listas sem interseção devem resultar em lista vazia
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_listas_vazias_retornam_lista_vazia():
    # Ambas as listas vazias: nenhum elemento comum
    assert common([], []) == []


def test_r1_uma_lista_vazia_retorna_lista_vazia():
    # Uma lista vazia torna a interseção vazia
    assert common([1, 2, 3], []) == []
    assert common([], [1, 2, 3]) == []


def test_r1_listas_identicas_retornam_elementos_unicos_ordenados():
    # Listas idênticas: resultado é o conjunto de elementos únicos, ordenado
    assert common([3, 1, 2, 1], [3, 1, 2, 1]) == [1, 2, 3]


def test_r1_elemento_unico_comum():
    # Valor-limite: um único elemento em comum
    assert common([7], [7]) == [7]


def test_r1_elementos_negativos_e_zero():
    # Valores negativos e zero também são comparados corretamente
    assert common([-3, 0, 2], [0, -3, 5]) == [-3, 0]


def test_r1_nao_modifica_listas_de_entrada():
    # Entradas não devem ser alteradas pela função
    l1 = [4, 2, 2, 1]
    l2 = [2, 4, 9]
    common(l1, l2)
    assert l1 == [4, 2, 2, 1]
    assert l2 == [2, 4, 9]
