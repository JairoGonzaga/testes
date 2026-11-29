"""Testes gerados pela condição B (agente) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grade 3x3 com k=3 deve retornar o caminho lexicograficamente mínimo [1, 2, 1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: k=1 deve retornar o menor valor da grade, [1]
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/fronteira] Grade mínima 2x2 com k=1 deve retornar o menor valor da grade (1)
    assert minPath([[4, 3], [2, 1]], 1) == [1]


def test_c4_r1():
    # [R1/fronteira] Grade mínima 2x2 com k=2: o menor caminho parte do 1 e vai ao vizinho de menor valor (2), resultando em [1, 2]
    assert minPath([[4, 3], [2, 1]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Caminho de comprimento k deve conter exatamente k valores (verificado com k=4 em grade 3x3)
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4) == [1, 2, 1, 2]


def test_c6_r1():
    # [R1/normal] Células podem ser revisitadas: o caminho mínimo de comprimento k pode repetir valores, como [1,2,1] no exemplo
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5) == [1, 2, 1, 2, 1]


def test_c7_r1():
    # [R1/normal] Grade 3x3 com o valor 1 num canto e k=2: caminho começa em 1 e segue para o vizinho de menor valor
    assert minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 2) == [1, 8]


def test_c8_r1():
    # [R1/normal] Com k=1 o resultado é sempre o menor valor da grade, mesmo quando ele não está no canto
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 1) == [1]
