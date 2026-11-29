"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef026_remove_duplicates."""

import math

import pytest

from alvo import remove_duplicates


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: remove os elementos que aparecem mais de uma vez e mantém a ordem
    r = remove_duplicates([1, 2, 3, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 4]


def test_c2_r1():
    # [R1/normal] Lista sem nenhum duplicado deve permanecer inalterada
    r = remove_duplicates([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c3_r1():
    # [R1/normal] Todos os elementos são duplicados: o resultado deve ser vazio
    r = remove_duplicates([1, 1, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Duplicado aparecendo três vezes deve ser removido por completo
    r = remove_duplicates([5, 5, 5, 7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Duplicados não consecutivos: o elemento repetido é removido e a ordem dos únicos é preservada
    r = remove_duplicates([4, 1, 4, 2, 1, 3])
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c6_r1():
    # [R1/normal] Ordem original dos elementos únicos deve ser mantida (não ordenar)
    r = remove_duplicates([9, 3, 7, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [9, 7, 1]


def test_c7_r1():
    # [R1/normal] Duplicado no início da lista
    r = remove_duplicates([2, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [3, 4]


def test_c8_r1():
    # [R1/normal] Duplicado no fim da lista
    r = remove_duplicates([1, 2, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c9_r1():
    # [R1/normal] Duplicado no meio da lista
    r = remove_duplicates([1, 2, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c10_r1():
    # [R1/normal] Inteiros negativos e zero tratados como quaisquer outros valores
    r = remove_duplicates([-1, 0, -1, 0, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c11_r1():
    # [R1/normal] Duplicados de números grandes
    r = remove_duplicates([1000, 2000, 1000, 3000])
    assert type(r).__name__ == 'list'
    assert r == [2000, 3000]


def test_c12_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia
    r = remove_duplicates([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse elemento
    r = remove_duplicates([42])
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c14_r1():
    # [R1/fronteira] Lista com exatamente dois elementos iguais: ambos são duplicados e são removidos
    r = remove_duplicates([7, 7])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Lista com exatamente dois elementos distintos: ambos são mantidos na mesma ordem
    r = remove_duplicates([7, 8])
    assert type(r).__name__ == 'list'
    assert r == [7, 8]


def test_c16_r1():
    # [R1/fronteira] Um único elemento repetido seguido de um único distinto no limite entre duplicado e único
    r = remove_duplicates([1, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c17_r1():
    # [R1/fronteira] Duplicado em posições extremas com um único no meio
    r = remove_duplicates([3, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c18_r1():
    # [R1/fronteira] Lista com apenas zeros: todos são duplicados
    r = remove_duplicates([0, 0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/fronteira] Par de valores iguais no limite entre negativo e positivo com repetição
    r = remove_duplicates([-3, 3, -3, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [4]
