"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grade 3x3 sequencial, caminho de tamanho 3
    r = minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: k=1 retorna o menor valor da grade
    r = minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c3_r1():
    # [R1/fronteira] Grade mínima 2x2 com k=1 (menor N permitido)
    r = minPath([[1, 2], [3, 4]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c4_r1():
    # [R1/fronteira] Grade 2x2 com k=2, verificando caminho lexicograficamente mínimo
    r = minPath([[1, 2], [3, 4]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c5_r1():
    # [R1/fronteira] Grade 2x2 com k=3, caminhos podem repetir células
    r = minPath([[1, 2], [3, 4]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grade 2x2 com valores embaralhados e k=2
    r = minPath([[4, 3], [2, 1]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c7_r1():
    # [R1/normal] Grade 2x2 com o mínimo 1 no canto, k=4
    r = minPath([[1, 4], [3, 2]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1, 3]


def test_c8_r1():
    # [R1/normal] Grade 3x3 com valor 1 no centro e k=2
    r = minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 3]


def test_c9_r1():
    # [R1/normal] Grade 3x3 com 1 em canto, k=4 exigindo caminho longo
    r = minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 1, 7]


def test_c10_r1():
    # [R1/fronteira] Grade 3x3 com k=1 e 1 na borda
    r = minPath([[9, 8, 1], [7, 6, 5], [4, 3, 2]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c11_r1():
    # [R1/fronteira] Grade 3x3 com k=2 onde o mínimo está em canto
    r = minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c12_r1():
    # [R1/normal] Grade 3x3 com valores em ordem decrescente e k=3
    r = minPath([[9, 8, 7], [6, 5, 4], [3, 2, 1]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c13_r1():
    # [R1/normal] Grade 3x3 com 1 no meio da linha superior e k=5
    r = minPath([[2, 1, 3], [4, 5, 6], [7, 8, 9]], 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2, 1]


def test_c14_r1():
    # [R1/fronteira] Grade 2x2 com k=5 para verificar consistência em caminhos mais longos
    r = minPath([[2, 4], [1, 3]], 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1, 2, 1]


def test_c15_r1():
    # [R1/normal] Grade 3x3 com k=6 misturando vizinhança
    r = minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 6)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 1, 4, 1, 4]


def test_c16_r1():
    # [R1/normal] Grade 4x4 sequencial com k=2
    r = minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c17_r1():
    # [R1/fronteira] Grade 4x4 com 1 no canto oposto e k=1
    r = minPath([[16, 15, 14, 13], [12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]


def test_c18_r1():
    # [R1/normal] Grade 2x2 com valores grandes fora da ordem e k=3
    r = minPath([[3, 4], [1, 2]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 1]


def test_c21_r1():
    # [R1/normal] Grade 3x3 com 1 no canto inferior direito e k=2
    r = minPath([[9, 8, 7], [6, 5, 4], [3, 2, 1]], 2)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c22_r1():
    # [R1/normal] Grade 2x2 com 1 na diagonal e k=4
    r = minPath([[1, 3], [4, 2]], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1, 3]


def test_c23_r1():
    # [R1/fronteira] Grade 3x3 com k=3 e 1 em posição central da borda
    r = minPath([[4, 1, 3], [5, 9, 6], [7, 8, 2]], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 3, 1]


def test_c24_r1():
    # [R1/normal] Grade 4x4 com k=1 e 1 no centro
    r = minPath([[16, 15, 14, 13], [12, 1, 10, 9], [8, 7, 6, 5], [4, 3, 2, 11]], 1)
    assert type(r).__name__ == 'list'
    assert r == [1]
