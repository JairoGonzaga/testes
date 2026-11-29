"""Testes gerados pela condição B (agente) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove todos os elementos que ocorrem mais de uma vez e mantém a ordem original
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/fronteira] Lista vazia devolve lista vazia
    assert remove_duplicates([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: ele ocorre uma vez, portanto é mantido
    assert remove_duplicates([7]) == [7]


def test_c4_r1():
    # [R1/normal] Sem nenhuma duplicata, a lista permanece igual e na mesma ordem
    assert remove_duplicates([5, 1, 4, 2]) == [5, 1, 4, 2]


def test_c5_r1():
    # [R1/normal] Todos os elementos são duplicados: o resultado é vazio
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_c6_r1():
    # [R1/normal] Elemento que ocorre três vezes também é removido por ocorrer mais de uma vez
    assert remove_duplicates([9, 4, 9, 9, 6]) == [4, 6]


def test_c7_r1():
    # [R1/normal] Ordem preservada: apenas os elementos únicos são mantidos na sequência em que aparecem na entrada
    assert remove_duplicates([3, 1, 2, 1, 3, 5]) == [2, 5]


def test_c8_r1():
    # [R1/normal] Duplicatas consecutivas e não consecutivas são ambas removidas
    assert remove_duplicates([1, 1, 2, 3, 3, 1]) == [2]


def test_c9_r1():
    # [R1/normal] Inteiros negativos e zero são tratados como quaisquer outros inteiros
    assert remove_duplicates([0, -1, 0, -2, -1, 3]) == [-2, 3]


def test_c10_r1():
    # [R1/fronteira] Inteiros muito grandes são comparados corretamente como iguais ou distintos
    assert remove_duplicates([10**30, 1, 10**30, 2]) == [1, 2]
