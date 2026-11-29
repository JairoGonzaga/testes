"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef116_sort_array."""

import math

import pytest

from alvo import sort_array


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordenação por número de bits 1 e depois valor decimal
    r = sort_array([1, 5, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo com zero incluído: 0 tem zero bits 1 e deve vir primeiro
    r = sort_array([1, 0, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3]


def test_c3_r1():
    # [R1/normal] Números com a mesma quantidade de bits 1 devem ser ordenados pelo valor decimal (3,5,6 têm dois bits 1)
    r = sort_array([6, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6]


def test_c4_r1():
    # [R1/normal] Números com um bit 1 (potências de dois) ordenados pelo valor decimal
    r = sort_array([8, 4, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 8]


def test_c5_r1():
    # [R1/normal] Mistura de quantidades de bits 1 diferentes, cada grupo ordenado por valor
    r = sort_array([7, 1, 3, 2, 6, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 4, 3, 6, 7]


def test_c6_r1():
    # [R1/normal] Entrada já ordenada segundo a regra deve permanecer igual
    r = sort_array([0, 1, 2, 3, 4, 5])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3, 5]


def test_c7_r1():
    # [R1/normal] Entrada em ordem inversa à regra, com números de mesma contagem de bits
    r = sort_array([7, 6, 5, 3])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 6, 7]


def test_c8_r1():
    # [R1/normal] Valores repetidos devem aparecer repetidos e agrupados corretamente
    r = sort_array([3, 1, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 2, 3, 3]


def test_c9_r1():
    # [R1/normal] Um único elemento deve ser retornado sem alteração
    r = sort_array([5])
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c10_r1():
    # [R1/fronteira] Lista vazia: nada a ordenar
    r = sort_array([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Somente zero, valor-limite inferior do domínio
    r = sort_array([0])
    assert type(r).__name__ == 'list'
    assert r == [0]


def test_c12_r1():
    # [R1/fronteira] Dois elementos com mesma contagem de bits 1, ordenação decimal de dois valores
    r = sort_array([2, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c13_r1():
    # [R1/fronteira] Elementos de contagem 0 e 1 próximos da fronteira entre grupos
    r = sort_array([2, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 2]


def test_c14_r1():
    # [R1/fronteira] Valores 15 e 16: 15 tem quatro bits 1, 16 tem um, então 16 deve vir antes
    r = sort_array([15, 16])
    assert type(r).__name__ == 'list'
    assert r == [16, 15]


def test_c15_r1():
    # [R1/fronteira] Valores 31 e 32 com contagens de bits 1 diferentes (5 e 1)
    r = sort_array([31, 32])
    assert type(r).__name__ == 'list'
    assert r == [32, 31]


def test_c16_r1():
    # [R1/normal] Grupo de mesma contagem de bits 1 separado por outros grupos, ordenado por valor
    r = sort_array([9, 10, 12, 3, 5])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 9, 10, 12]


def test_c17_r1():
    # [R1/normal] Todos os elementos com três bits 1, ordenados por valor decimal
    r = sort_array([11, 13, 14, 7])
    assert type(r).__name__ == 'list'
    assert r == [7, 11, 13, 14]


def test_c18_r1():
    # [R1/normal] Lista com muitos zeros e uns, verificando estabilidade da ordenação por valor
    r = sort_array([1, 0, 1, 0, 1])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 1, 1, 1]


def test_c19_r1():
    # [R1/normal] Números maiores com contagens de bits 1 variadas
    r = sort_array([100, 7, 64, 3])
    assert type(r).__name__ == 'list'
    assert r == [64, 3, 7, 100]


def test_c20_r1():
    # [R1/normal] Sequência de 0 a 8 embaralhada, verificando a ordenação completa
    r = sort_array([8, 3, 0, 5, 6, 1, 7, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 8, 3, 5, 6, 7]
