"""Testes gerados pela condição B (agente) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove todos os elementos que ocorrem mais de uma vez e mantém a ordem original
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_c2_r1():
    # [R1/fronteira] Lista vazia retorna lista vazia
    assert remove_duplicates([]) == []


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: esse elemento ocorre uma vez, logo é mantido
    assert remove_duplicates([7]) == [7]


def test_c4_r1():
    # [R1/normal] Lista sem nenhuma duplicata é retornada inalterada
    assert remove_duplicates([5, 1, 3, 9]) == [5, 1, 3, 9]


def test_c5_r1():
    # [R1/normal] Todos os elementos são duplicados: nenhum deve permanecer
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_c6_r1():
    # [R1/normal] Elemento que ocorre três vezes também é removido por ocorrer mais de uma vez
    assert remove_duplicates([4, 4, 4, 5]) == [5]


def test_c7_r1():
    # [R1/normal] A ordem dos elementos mantidos é a da entrada, não a ordenada
    assert remove_duplicates([9, 3, 9, 1, 7, 3, 2]) == [1, 7, 2]


def test_c8_r1():
    # [R1/normal] Duplicatas em posições não adjacentes são identificadas corretamente
    assert remove_duplicates([10, 20, 30, 10, 40, 30, 50]) == [20, 40, 50]


def test_c9_r1():
    # [R1/normal] Inteiros negativos e zero são tratados como quaisquer outros valores
    assert remove_duplicates([0, -1, 0, -2, -1, 3]) == [-2, 3]


def test_c10_r1():
    # [R1/fronteira] Duplicata do primeiro e do último elemento da lista são removidas
    assert remove_duplicates([6, 8, 9, 6]) == [8, 9]
