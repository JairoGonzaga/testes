"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove os elementos que ocorrem mais de uma vez e mantém a ordem
    r = remove_duplicates([1, 2, 3, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista sem nenhuma duplicata deve permanecer igual
    r = remove_duplicates([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos iguais: nenhum deve sobrar
    r = remove_duplicates([5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Um único elemento sem repetição deve ser mantido
    r = remove_duplicates([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Duplicata no início da lista: ambas as ocorrências são removidas
    r = remove_duplicates([1, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c6_r1():
    # [R1/normal] Duplicata no fim da lista: ambas as ocorrências são removidas
    r = remove_duplicates([1, 2, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c7_r1():
    # [R1/normal] Ordem de primeira aparição preservada entre os elementos restantes
    r = remove_duplicates([4, 2, 4, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 3]


def test_c8_r1():
    # [R1/normal] Elementos únicos intercalados com elementos repetidos
    r = remove_duplicates([1, 2, 1, 3, 2, 5])
    assert type(r).__name__ == 'list'
    assert r == [3, 5]


def test_c9_r1():
    # [R1/normal] Valores negativos repetidos devem ser removidos
    r = remove_duplicates([-1, 2, -1, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c10_r1():
    # [R1/normal] Zero repetido deve ser removido e zero único mantido
    r = remove_duplicates([0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c11_r1():
    # [R1/normal] Par de elementos iguais consecutivos seguido de um elemento único
    r = remove_duplicates([2, 2, 9])
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c12_r1():
    # [R1/normal] Elementos repetidos não consecutivos separados por outros únicos
    r = remove_duplicates([3, 1, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Lista vazia: resultado deve ser lista vazia
    r = remove_duplicates([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Dois elementos iguais: ambos removidos, resultado vazio
    r = remove_duplicates([8, 8])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Dois elementos distintos: ambos mantidos na ordem
    r = remove_duplicates([8, 9])
    assert type(r).__name__ == 'list'
    assert r == [8, 9]


def test_c16_r1():
    # [R1/fronteira] Ocorrência tripla de um elemento: todas removidas, outro único mantido
    r = remove_duplicates([1, 1, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c17_r1():
    # [R1/fronteira] Elemento que aparece exatamente duas vezes é removido (limite de 'mais de uma vez')
    r = remove_duplicates([4, 6, 4])
    assert type(r).__name__ == 'list'
    assert r == [6]


def test_c18_r1():
    # [R1/fronteira] Elemento que aparece exatamente uma vez é mantido (limite inferior)
    r = remove_duplicates([4, 6, 5])
    assert type(r).__name__ == 'list'
    assert r == [4, 6, 5]


def test_c19_r1():
    # [R1/normal] Lista com números grandes repetidos e únicos
    r = remove_duplicates([1000, 2000, 1000, 3000])
    assert type(r).__name__ == 'list'
    assert r == [2000, 3000]


def test_c20_r1():
    # [R1/normal] Entrada invertida em relação à ordem de primeira aparição, com repetição
    r = remove_duplicates([5, 4, 3, 4, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [3, 6]


def test_c21_r1():
    # [R1/normal] Mistura de negativos, zero e positivos com duplicatas
    r = remove_duplicates([-2, 0, 2, -2, 0, 7])
    assert type(r).__name__ == 'list'
    assert r == [2, 7]


def test_c22_r1():
    # [R1/normal] Lista longa de pequenos valores alternando repetições
    r = remove_duplicates([1, 2, 1, 2, 3, 4, 3, 5])
    assert type(r).__name__ == 'list'
    assert r == [4, 5]
