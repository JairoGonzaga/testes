"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grid 3x3 sequencial, k=3, caminho mínimo [1,2,1]
    r = minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: k=1 retorna o menor valor da grade
    r = minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c3_r1():
    # [R1/fronteira] Menor grade permitida (N=2) com k=1
    r = minPath([[1, 2], [3, 4]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c4_r1():
    # [R1/fronteira] N=2 com k=2, caminho de dois passos mínimo
    r = minPath([[1, 2], [3, 4]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c5_r1():
    # [R1/fronteira] N=2 com k=3, caminho pode revisitar células
    r = minPath([[1, 2], [3, 4]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grade 2x2 com valor 1 no canto, k=4
    r = minPath([[4, 3], [2, 1]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2]


def test_c7_r1():
    # [R1/normal] Grade 3x3 com 1 no centro, k=2 deve começar pelo centro
    r = minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c8_r1():
    # [R1/normal] Grade 3x3 embaralhada, k=1 retorna [1]
    r = minPath([[2, 7, 4], [9, 1, 3], [5, 8, 6]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c9_r1():
    # [R1/normal] Grade 3x3 com 1 no canto, k=3 caminho lexicograficamente mínimo
    r = minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 1]


def test_c10_r1():
    # [R1/normal] Grade 3x3 com 1 e 2 adjacentes, k=4
    r = minPath([[1, 2, 3], [9, 8, 7], [4, 5, 6]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2]


def test_c11_r1():
    # [R1/fronteira] k=5 em grade 2x2 para verificar tamanho do caminho
    r = minPath([[3, 1], [2, 4]], 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1, 3, 1]


def test_c12_r1():
    # [R1/normal] Grade 4x4 sequencial, k=2
    r = minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c13_r1():
    # [R1/normal] Grade 4x4 com 1 no canto oposto, k=3
    r = minPath([[16, 15, 14, 13], [12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c14_r1():
    # [R1/normal] Grade 3x3 onde o mínimo está numa borda central, k=2
    r = minPath([[8, 1, 6], [3, 5, 7], [4, 9, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 5]


def test_c15_r1():
    # [R1/normal] Grade 2x2 com k=6 para caminho mais longo
    r = minPath([[2, 4], [1, 3]], 6)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2, 1, 2]


def test_c16_r1():
    # [R1/fronteira] Grade 3x3, k=1 com 1 no meio da primeira linha
    r = minPath([[5, 1, 9], [2, 6, 3], [7, 8, 4]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c17_r1():
    # [R1/normal] Grade 3x3 com valores altos concentrados, k=3
    r = minPath([[9, 8, 7], [1, 2, 3], [6, 5, 4]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c18_r1():
    # [R1/normal] Grade 2x2 com 1 e 2 na diagonal, k=2
    r = minPath([[1, 4], [3, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c19_r1():
    # [R1/normal] Grade 3x3 com 1 e 2 em cantos opostos, k=3
    r = minPath([[1, 5, 6], [4, 3, 7], [8, 9, 2]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 1]


def test_c20_r1():
    # [R1/fronteira] Grade 3x3, k=2 com 1 em canto e vizinho 2
    r = minPath([[1, 3, 9], [2, 8, 7], [6, 5, 4]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c21_r1():
    # [R1/invalida] k igual a zero, fora do domínio (k positivo)
    r = minPath([[1, 2], [3, 4]], 0)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c22_r1():
    # [R1/invalida] k negativo, fora do domínio (k positivo)
    r = minPath([[1, 2], [3, 4]], -1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c24_r1():
    # [R1/normal] Grade 3x3 embaralhada, k=4
    r = minPath([[7, 1, 8], [3, 9, 2], [6, 4, 5]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 1, 7]
