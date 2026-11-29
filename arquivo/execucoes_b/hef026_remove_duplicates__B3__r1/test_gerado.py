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
    # [R1/normal] Lista sem nenhum duplicado deve permanecer igual
    r = remove_duplicates([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c3_r1():
    # [R1/normal] Todos os elementos duplicados (um único valor repetido) devem ser removidos
    r = remove_duplicates([5, 5, 5])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Duplicados em posições intercaladas: todas as ocorrências de valores repetidos são removidas
    r = remove_duplicates([1, 2, 1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c5_r1():
    # [R1/normal] Ordem preservada: o primeiro elemento único de cada valor não se move de posição relativa
    r = remove_duplicates([3, 1, 2, 1, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c6_r1():
    # [R1/normal] Números negativos repetidos devem ser removidos
    r = remove_duplicates([-1, -2, -1, 0])
    assert type(r).__name__ == 'list'
    assert r == [-2, 0]


def test_c7_r1():
    # [R1/normal] Zero repetido deve ser removido e zero único mantido
    r = remove_duplicates([0, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c8_r1():
    # [R1/normal] Duplicados não consecutivos separados por outros valores
    r = remove_duplicates([7, 8, 9, 7])
    assert type(r).__name__ == 'list'
    assert r == [8, 9]


def test_c9_r1():
    # [R1/normal] Mistura de valores únicos e repetidos no início e no fim da lista
    r = remove_duplicates([4, 4, 6, 5, 6])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c10_r1():
    # [R1/normal] Valor que aparece exatamente duas vezes é removido completamente
    r = remove_duplicates([10, 20, 10])
    assert type(r).__name__ == 'list'
    assert r == [20]


def test_c11_r1():
    # [R1/normal] Valor que aparece três vezes é removido completamente
    r = remove_duplicates([2, 3, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c12_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento a remover, resultado vazio
    r = remove_duplicates([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento: ocorre uma vez, portanto é mantido
    r = remove_duplicates([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos iguais: ambos ocorrem mais de uma vez? Não, ocorrem duas vezes, logo ambos são removidos
    r = remove_duplicates([9, 9])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos distintos: nenhum duplicado, ambos mantidos na mesma ordem
    r = remove_duplicates([9, 8])
    assert type(r).__name__ == 'list'
    assert r == [9, 8]


def test_c16_r1():
    # [R1/fronteira] Valor único no início e no fim da lista, com repetido no meio
    r = remove_duplicates([1, 2, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c17_r1():
    # [R1/fronteira] Limite de valores grandes: inteiros grandes repetidos são removidos e um único é mantido
    r = remove_duplicates([1000000, 1000000, 999999])
    assert type(r).__name__ == 'list'
    assert r == [999999]


def test_c18_r1():
    # [R1/fronteira] Todos os elementos são iguais e aparecem muitas vezes: resultado vazio
    r = remove_duplicates([3, 3, 3, 3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/fronteira] Lista de duplicados em pares alternados: todos removidos
    r = remove_duplicates([1, 2, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/normal] Lista com único valor sem repetição entre muitos duplicados: apenas o único permanece
    r = remove_duplicates([6, 6, 7, 6, 6])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c21_r1():
    # [R1/normal] Ordem original preservada entre valores únicos com duplicados entre eles
    r = remove_duplicates([5, 4, 3, 4, 2, 5, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 2, 1]
