"""Testes gerados pela condição B (agente) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: grid 3x3 crescente, k=3 deve retornar o caminho lexicograficamente mínimo [1, 2, 1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: grid 3x3 embaralhado, k=1 deve retornar o menor valor do grid [1]
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/fronteira] k=1 com grid 2x2: retorna apenas o menor valor do grid
    assert minPath([[4, 3], [2, 1]], 1) == [1]


def test_c4_r1():
    # [R1/fronteira] Grid mínimo N=2 com k=2: o caminho de menor valor é o menor valor seguido do menor vizinho
    assert minPath([[1, 2], [3, 4]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Caminhos podem repetir células: com k=3 em grid 2x2 onde 1 vizinho de 2 e 3 é o menor valor, o caminho [1,2,1] é válido e retornado
    assert minPath([[1, 2], [3, 4]], 3) == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grid 2x2 com k=4: padrão alternado entre a menor célula e seu menor vizinho
    assert minPath([[1, 2], [3, 4]], 4) == [1, 2, 1, 2]


def test_c7_r1():
    # [R1/normal] Grid 2x2 com valor 1 no canto: o caminho deve começar pelo 1 e seguir para o vizinho de menor valor
    assert minPath([[2, 4], [1, 3]], 2) == [1, 2]


def test_c8_r1():
    # [R1/normal] Grid 3x3 com k=2: o menor caminho começa em 1 e continua com o menor vizinho de 1
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2) == [1, 2]


def test_c9_r1():
    # [R1/normal] Caminho restrito às bordas do grid: o 1 está em um canto e o caminho nunca sai do grid
    assert minPath([[9, 8, 7], [6, 5, 4], [3, 2, 1]], 4) == [1, 2, 1, 2]


def test_c10_r1():
    # [R1/normal] Grid 4x4 com k=3: retorna o caminho lexicograficamente mínimo de comprimento 3
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 3) == [1, 2, 1]


def test_c11_r1():
    # [R1/normal] Grid 2x2 com k=1 onde o menor valor não está no canto: retorna o menor valor
    assert minPath([[3, 1], [4, 2]], 1) == [1]
