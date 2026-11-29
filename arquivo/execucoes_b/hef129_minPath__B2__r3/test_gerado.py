"""Testes gerados pela condição B2 (agente v2) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: grid 3x3 sequencial, k=3 retorna [1, 2, 1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: grid 3x3 embaralhado, k=1 retorna [1] (menor valor do grid)
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/normal] Grid 2x2 com k=1 retorna o menor valor, que é 1
    assert minPath([[1, 2], [3, 4]], 1) == [1]


def test_c4_r1():
    # [R1/normal] Grid 2x2 com k=2: o caminho lexicograficamente mínimo começa em 1 e vai ao vizinho de menor valor (2)
    assert minPath([[1, 2], [3, 4]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Grid 2x2 com k=3: caminho [1,2,1], pois células podem ser revisitadas
    assert minPath([[1, 2], [3, 4]], 3) == [1, 2, 1]


def test_c6_r1():
    # [R1/normal] Grid 2x2 com k=4: o padrão de revisita continua [1,2,1,2]
    assert minPath([[1, 2], [3, 4]], 4) == [1, 2, 1, 2]


def test_c7_r1():
    # [R1/normal] Grid 2x2 com valores embaralhados, k=2: o valor 1 está na diagonal e o caminho deve começar em 1 e ir ao vizinho de menor valor
    assert minPath([[4, 3], [2, 1]], 2) == [1, 2]


def test_c8_r1():
    # [R1/normal] Grid 3x3 com k=2: 1 no centro, vizinhos 2,4,6,8; o menor vizinho é 2
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 2) == [1, 2]


def test_c9_r1():
    # [R1/normal] Grid 3x3 com 1 no canto: k=2 deve escolher o menor vizinho de 1 (2 ou 4 ao redor)
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2) == [1, 2]


def test_c10_r1():
    # [R1/normal] Grid 3x3 com k=4 em valores sequenciais: caminho [1,2,1,2]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4) == [1, 2, 1, 2]


def test_c11_r1():
    # [R1/normal] Grid 3x3 com k=5 em valores sequenciais: caminho [1,2,1,2,1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5) == [1, 2, 1, 2, 1]


def test_c12_r1():
    # [R1/normal] Grid 3x3 com 1 no canto superior direito e k=3: caminho começa em 1 e segue o menor vizinho
    assert minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 3) == [1, 8, 1]


def test_c13_r1():
    # [R1/normal] Grid 4x4 sequencial com k=1 retorna [1]
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 1) == [1]


def test_c14_r1():
    # [R1/normal] Grid 4x4 sequencial com k=3: caminho [1,2,1] pois 1 e 2 são adjacentes
    assert minPath([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 3) == [1, 2, 1]


def test_c15_r1():
    # [R1/normal] Grid 2x2 com 1 e 2 adjacentes: k=2 com a ordem invertida no layout, caminho [1,2]
    assert minPath([[2, 1], [4, 3]], 2) == [1, 2]


def test_c16_r1():
    # [R1/normal] Grid 3x3 em que 1 está ao lado de 3 e 2 fica longe: k=2 deve escolher 3 como sucessor (menor vizinho de 1)
    assert minPath([[1, 3, 9], [8, 7, 6], [5, 4, 2]], 2) == [1, 3]


def test_c17_r1():
    # [R1/normal] Grid 2x2 com k=5: padrão alternado [1,2,1,2,1]
    assert minPath([[1, 2], [3, 4]], 5) == [1, 2, 1, 2, 1]


def test_c18_r1():
    # [R1/fronteira] Grid de tamanho mínimo N=2 com k=1 (limite inferior de k)
    assert minPath([[4, 1], [3, 2]], 1) == [1]


def test_c19_r1():
    # [R1/fronteira] Grid 3x3 com k grande (k=6), verificando que o caminho tem exatamente k elementos
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 6) == [1, 2, 1, 2, 1, 2]


def test_c20_r1():
    # [R1/fronteira] Grid 3x3 com 1 no centro e k=3: o caminho começa em 1 (o menor valor), mesmo sendo o centro
    assert minPath([[9, 8, 7], [6, 1, 5], [4, 3, 2]], 3) == [1, 2, 1]


def test_c21_r1():
    # [R1/invalida] Caminho de tamanho k=0 não é positivo, viola a especificação de k como inteiro positivo
    with pytest.raises(ValueError):
        minPath([[1, 2], [3, 4]], 0)


def test_c22_r1():
    # [R1/invalida] k negativo não é inteiro positivo, viola a especificação
    with pytest.raises(ValueError):
        minPath([[1, 2], [3, 4]], -1)
