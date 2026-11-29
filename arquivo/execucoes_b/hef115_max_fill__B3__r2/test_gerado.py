"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef115_max_fill."""

import math

import pytest

from alvo import max_fill


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: grid 3x4 com capacidade 1, resultado esperado 6
    r = max_fill([[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: grid 4x4 com capacidade 2, resultado esperado 5
    r = max_fill([[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: grid sem água, resultado esperado 0
    r = max_fill([[0, 0, 0], [0, 0, 0]], 5)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Grid de uma única linha com uma unidade de água e capacidade 1
    r = max_fill([[1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Grid de uma única linha com uma unidade de água e capacidade maior que 1
    r = max_fill([[1]], 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Grid de uma única linha com várias unidades de água, cabendo tudo em um balde
    r = max_fill([[1, 1, 1]], 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Grid de uma única linha com várias unidades que excedem a capacidade, exigindo vários baldes
    r = max_fill([[1, 1, 1, 1, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Grid com todos os poços cheios e capacidade 1, cada unidade exige um balde
    r = max_fill([[1, 1], [1, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/normal] Grid com todos os poços cheios e capacidade igual ao tamanho de cada poço
    r = max_fill([[1, 1], [1, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Uma única linha com uma unidade de água em cada poço isolado, capacidade 2
    r = max_fill([[1, 0, 1, 0, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Grid 2x2 com apenas um poço cheio e capacidade 10
    r = max_fill([[0, 0], [0, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/normal] Grid em que cada linha tem apenas uma unidade e capacidade 3
    r = max_fill([[1, 0], [0, 1], [1, 0]], 3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/normal] Grid com capacidade no valor máximo 10 e um poço com volume maior que a capacidade
    r = max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] Grid 1x1 vazio com capacidade 1
    r = max_fill([[0]], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Capacidade mínima permitida (1) com grid de poços vazios, resultado zero
    r = max_fill([[0, 0], [0, 0]], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Capacidade máxima permitida (10) com grid de uma linha que exige exatamente um balde
    r = max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Capacidade logo acima do máximo (11), fora do domínio das constraints
    r = max_fill([[1, 1]], 11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Grid com uma única linha, limite inferior de tamanho do grid
    r = max_fill([[0, 1, 0]], 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] Capacidade negativa, fora do domínio
    r = max_fill([[1, 0]], -1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/invalida] Grid vazio, violando 1 <= grid.length
    r = max_fill([], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/invalida] Valor de grid fora de 0 | 1, violando a constraint grid[i][j] -> 0 | 1
    r = max_fill([[2, 0]], 1)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c24_r1():
    # [R1/invalida] Linhas de tamanhos diferentes, violando a constraint de comprimento uniforme
    r = max_fill([[1, 0], [1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 2
