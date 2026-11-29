"""Testes gerados pela condição B (agente) para hef129_minPath."""

import math

import pytest

from alvo import minPath


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: grid 3x3 com k=3 deve retornar o caminho lexicograficamente mínimo [1, 2, 1]
    assert minPath([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3) == [1, 2, 1]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: k=1 deve retornar o menor valor da grade, [1]
    assert minPath([[5, 9, 3], [4, 1, 6], [7, 8, 2]], 1) == [1]


def test_c3_r1():
    # [R1/fronteira] Grade mínima N=2 com k=1 deve retornar o menor valor, [1]
    assert minPath([[2, 3], [4, 1]], 1) == [1]


def test_c4_r1():
    # [R1/fronteira] Grade mínima N=2 com k=2: o caminho mínimo parte do 1 e vai ao vizinho de menor valor (2), resultando em [1, 2]
    assert minPath([[1, 2], [3, 4]], 2) == [1, 2]


def test_c5_r1():
    # [R1/normal] Caminho de comprimento k deve conter exatamente k valores; com k=4 em grade 2x2 o retorno tem 4 elementos
    assert minPath([[1, 2], [3, 4]], 4) == [1, 2, 1, 2]


def test_c6_r1():
    # [R1/normal] Células podem ser revisitadas (o caminho não precisa ter células distintas): com k maior que o número de células distintas do caminho ótimo, valores repetem
    assert minPath([[1, 2], [3, 4]], 5) == [1, 2, 1, 2, 1]


def test_c7_r1():
    # [R1/fronteira] Grade 2x2 com valor 1 em canto e k=3 para checar que o caminho começa no menor valor possível
    assert minPath([[4, 3], [2, 1]], 3) == [1, 2, 1]


def test_c8_r1():
    # [R1/normal] Caminho lexicograficamente mínimo deve preferir vizinho de menor valor a cada passo, mesmo que isso não seja o menor valor global no próximo passo
    assert minPath([[1, 9, 8], [7, 6, 5], [4, 3, 2]], 2) == [1, 7]


def test_c9_r1():
    # [R1/invalida] Grade vazia não respeita N>=2; entrada inválida deve levantar exceção
    with pytest.raises(Exception):
        minPath([], 2)


def test_c10_r1():
    # [R1/invalida] Grade com N=1 viola a restrição N>=2
    with pytest.raises(Exception):
        minPath([[1]], 1)
