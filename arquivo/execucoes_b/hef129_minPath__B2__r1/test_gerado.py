"""Testes gerados pela condição B2 (agente v2) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: grid 3x3 sequencial, k=3
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: k=1 retorna o menor valor da grade
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/fronteira] k=1 com grade 2x2 retorna o menor valor (1)
    assert minPath([[1, 2], [3, 4]], 1) == [1]


def test_c4_r1():
    # [R1/normal] Grade 2x2, k=2: caminho lexicograficamente mínimo a partir de 1 com vizinho 2
    assert minPath([[1, 2], [3, 4]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Grade 2x2 com menor valor em posição diferente; k=2
    assert minPath([[4, 3], [2, 1]], 2) == [1, 2]


def test_c6_r1():
    # [R1/normal] Grade 2x2, k=3: 1 seguido do menor vizinho e depois volta ao 1
    assert minPath([[1, 2], [3, 4]], 3) == [1, 2, 1]


def test_c7_r1():
    # [R1/normal] Grade 3x3 com 1 no centro, k=1
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 1) == [1]


def test_c8_r1():
    # [R1/normal] Grade 3x3 com 1 no centro, k=2: começa em 1 e vai ao menor vizinho (2 em [2,2]? vizinhos do centro são 8,6,5,3)
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 2) == [1, 3]


def test_c9_r1():
    # [R1/normal] Grade 3x3, k=4 com caminho lexicográfico mínimo, valores podem repetir cells
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4) == [1, 2, 1, 2]


def test_c10_r1():
    # [R1/normal] Grade 3x3, k=5 alternando entre 1 e seu vizinho mínimo
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5) == [1, 2, 1, 2, 1]


def test_c11_r1():
    # [R1/normal] Grade 3x3 com 1 no canto, k=2: vizinhos de (0,0) são 2 e 4; menor é 2
    assert minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 2) == [1, 9]


def test_c12_r1():
    # [R1/normal] Grade 3x3 com 1 no canto, k=2 com vizinho 2 disponível
    assert minPath([[1, 8, 9], [7, 6, 5], [4, 3, 2]], 2) == [1, 8]


def test_c13_r1():
    # [R1/normal] Grade 4x4 sequencial, k=2
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 2) == [1, 2]


def test_c14_r1():
    # [R1/fronteira] Menor tamanho de grade N=2 com k=1 e 1 num canto oposto
    assert minPath([[4, 1], [3, 2]], 1) == [1]


def test_c15_r1():
    # [R1/normal] Grade 3x3, k=1 com 1 em canto inferior direito
    assert minPath([[9, 8, 7], [6, 5, 4], [3, 2, 1]], 1) == [1]


def test_c16_r1():
    # [R1/normal] Grade 3x3, k=6: caminho lexicográfico mínimo de comprimento 6
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 6) == [1, 2, 1, 2, 1, 2]


def test_c17_r1():
    # [R1/normal] Grade 3x3, k=7 comprimento ímpar grande
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 7) == [1, 2, 1, 2, 1, 2, 1]


def test_c18_r1():
    # [R1/normal] Grade 2x2 com 1 e vizinhos 3 e 2; k=3 deve escolher vizinho 2
    assert minPath([[1, 3], [4, 2]], 3) == [1, 3, 1]


def test_c19_r1():
    # [R1/normal] Grade 3x3 onde menor valor está no meio da borda, k=3
    assert minPath([[9, 8, 7], [6, 5, 4], [1, 3, 2]], 3) == [1, 2, 1]


def test_c20_r1():
    # [R1/normal] Grade 3x3 com ordem reversa, k=2
    assert minPath([[9, 8, 7], [6, 5, 4], [3, 2, 1]], 2) == [1, 2]


def test_c21_r1():
    # [R1/normal] Grade 3x3 com 1 no centro, k=3: 1, vizinho mínimo, 1
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 3) == [1, 3, 1]
