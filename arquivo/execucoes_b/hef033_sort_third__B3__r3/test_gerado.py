"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef033_sort_third."""

import math

import pytest

from alvo import sort_third


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista de tamanho 3, nenhum índice múltiplo de 3 além do 0
    r = sort_third([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: índices 0, 3 e 6 são reordenados, demais permanecem
    r = sort_third([5, 6, 3, 4, 8, 9, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 6, 3, 4, 8, 9, 5]


def test_c3_r1():
    # [R1/fronteira] Lista vazia: nenhum índice a ordenar
    r = sort_third([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento (índice 0 é múltiplo de 3)
    r = sort_third([7])
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/fronteira] Lista de dois elementos: apenas índice 0 é múltiplo de 3
    r = sort_third([9, 1])
    assert type(r).__name__ == 'list'
    assert r == [9, 1]


def test_c6_r1():
    # [R1/fronteira] Lista de quatro elementos: índices 0 e 3 formam o grupo a ordenar
    r = sort_third([8, 2, 5, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 5, 8]


def test_c7_r1():
    # [R1/fronteira] Lista de quatro elementos já com os índices 0 e 3 em ordem crescente
    r = sort_third([1, 2, 3, 4])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c8_r1():
    # [R1/fronteira] Lista de quatro elementos com índices 0 e 3 em ordem decrescente
    r = sort_third([4, 2, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4]


def test_c9_r1():
    # [R1/fronteira] Lista de sete elementos: índices 0, 3 e 6 formam o grupo a ordenar
    r = sort_third([7, 1, 1, 3, 1, 1, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 1, 1, 3, 1, 1, 7]


def test_c10_r1():
    # [R1/fronteira] Lista de seis elementos: último índice múltiplo de 3 é o 3, não o 5
    r = sort_third([6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 4, 6, 2, 1]


def test_c11_r1():
    # [R1/normal] Valores repetidos nos índices múltiplos de 3
    r = sort_third([3, 9, 1, 3, 2, 8])
    assert type(r).__name__ == 'list'
    assert r == [3, 9, 1, 3, 2, 8]


def test_c12_r1():
    # [R1/normal] Valores negativos nos índices múltiplos de 3
    r = sort_third([-1, 4, 2, -5, 0, 3, 1])
    assert type(r).__name__ == 'list'
    assert r == [-5, 4, 2, -1, 0, 3, 1]


def test_c13_r1():
    # [R1/normal] Lista com todos os elementos iguais
    r = sort_third([2, 2, 2, 2, 2, 2])
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2, 2]


def test_c14_r1():
    # [R1/normal] Lista com zeros e valores positivos misturados
    r = sort_third([0, 0, 5, 0, 1, 0, 0, 4, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 5, 0, 1, 0, 0, 4, 0]


def test_c15_r1():
    # [R1/normal] Lista de nove elementos com grupo de índices 0, 3, 6 desordenado
    r = sort_third([9, 8, 7, 6, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'list'
    assert r == [3, 8, 7, 6, 5, 4, 9, 2, 1]


def test_c16_r1():
    # [R1/normal] Lista de tamanho 10 com índices 0, 3, 6, 9 a reordenar
    r = sort_third([10, 1, 2, 4, 3, 5, 6, 8, 7, 0])
    assert type(r).__name__ == 'list'
    assert r == [0, 1, 2, 4, 3, 5, 6, 8, 7, 10]


def test_c17_r1():
    # [R1/normal] Lista de inteiros já totalmente ordenada crescentemente
    r = sort_third([1, 2, 3, 4, 5, 6, 7, 8, 9])
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_c18_r1():
    # [R1/normal] Lista com valores de ponto flutuante nos índices múltiplos de 3
    r = sort_third([2.5, 1.0, 0.5, 1.5, 3.0, 0.1])
    assert type(r).__name__ == 'list'
    assert r == pytest.approx([1.5, 1.0, 0.5, 2.5, 3.0, 0.1], rel=1e-06, abs=1e-06)


def test_c19_r1():
    # [R1/normal] Lista de strings: índices múltiplos de 3 são ordenados lexicograficamente
    r = sort_third(['c', 'x', 'y', 'a', 'z', 'b'])
    assert type(r).__name__ == 'list'
    assert r == ['a', 'x', 'y', 'c', 'z', 'b']


def test_c20_r1():
    # [R1/normal] Lista com valores de magnitudes muito diferentes nos índices múltiplos de 3
    r = sort_third([1000, 1, 1, 5, 1, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == [1, 1, 1, 5, 1, 1, 1000]
