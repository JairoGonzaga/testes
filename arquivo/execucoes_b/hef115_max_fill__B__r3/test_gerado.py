"""Testes gerados pela condição B (agente) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grid com 6 unidades de água, capacidade 1 deve exigir 6 descidas do balde
    assert max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1) == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: capacidade 2 com 9 unidades de água resulta em 5 descidas (ceil por poço, somadas)
    assert max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2) == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: grid sem água deve retornar 0 descidas
    assert max_fill([[0, 0, 0], [0, 0, 0]], 5) == 0


def test_c4_r1():
    # [R1/fronteira] Grid de um único poço com uma unidade de água e capacidade 1 deve exigir exatamente 1 descida
    assert max_fill([[1]], 1) == 1


def test_c5_r1():
    # [R1/fronteira] Grid de um único poço vazio deve retornar 0
    assert max_fill([[0]], 1) == 0


def test_c6_r1():
    # [R1/fronteira] Poço cheio com capacidade igual ao volume de água deve exigir uma única descida
    assert max_fill([[1, 1, 1, 1, 1]], 5) == 1


def test_c7_r1():
    # [R1/fronteira] Capacidade máxima (10) com poço de 10 unidades deve exigir uma única descida
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 1


def test_c8_r1():
    # [R1/fronteira] Capacidade máxima (10) com poço de 11 unidades deve exigir 2 descidas (arredondamento para cima)
    assert max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10) == 2


def test_c9_r1():
    # [R1/normal] Capacidade 1 com um único poço de 3 unidades exige 3 descidas
    assert max_fill([[1, 1, 1]], 1) == 3


def test_c10_r1():
    # [R1/normal] Cada poço é contado de forma independente: dois poços de 3 unidades com capacidade 2 exigem 4 descidas (2 por poço)
    assert max_fill([[1, 1, 1], [1, 1, 1]], 2) == 4


def test_c11_r1():
    # [R1/normal] Grid com 100 linhas de 1 poço com 1 unidade cada, capacidade 1, deve exigir 100 descidas
    assert max_fill([[1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1]], 1) == 100


def test_c12_r1():
    # [R1/invalida] Capacidade igual a 0 está fora da restrição 1 <= capacity; não há regra de retorno definida, espera-se erro de validação
    with pytest.raises(ValueError):
        max_fill([[1, 1]], 0)


def test_c13_r1():
    # [R1/invalida] Capacidade acima do máximo permitido (11) viola a restrição 1 <= capacity <= 10
    with pytest.raises(ValueError):
        max_fill([[1, 1]], 11)


def test_c14_r1():
    # [R1/invalida] Valor de célula fora de {0,1} viola a restrição grid[i][j] -> 0 | 1
    with pytest.raises(ValueError):
        max_fill([[0, 2], [1, 0]], 1)
