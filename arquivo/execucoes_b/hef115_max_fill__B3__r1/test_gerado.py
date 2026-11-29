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
    # [R1/normal] Poço único com uma unidade de água e capacidade 1
    r = max_fill([[1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/normal] Poço único com quatro unidades e capacidade 2, deve precisar de 2 descidas
    r = max_fill([[1, 1, 1, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Poço único com três unidades e capacidade 2, arredondamento para cima (2 descidas)
    r = max_fill([[1, 1, 1]], 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Uma linha com água e um poço vazio, capacidade 3
    r = max_fill([[0, 0, 0, 0], [1, 1, 0, 0]], 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Grid com todos os poços cheios, capacidade 1, total de descidas igual ao número de unidades
    r = max_fill([[1, 1], [1, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c9_r1():
    # [R1/normal] Grid com todos os poços cheios e capacidade 10 (máxima), 2x2 cheio resultando em 4 descidas
    r = max_fill([[1, 1], [1, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Poços com quantidades distintas de água e capacidade 3
    r = max_fill([[1, 0, 1, 1, 0], [0, 1, 0, 0, 1], [1, 1, 1, 0, 0]], 3)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/fronteira] Limite inferior de grid: uma única célula vazia (zero descidas)
    r = max_fill([[0]], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Limite inferior de capacidade (1) com múltiplos poços
    r = max_fill([[1, 0], [1, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/fronteira] Limite superior de capacidade (10) com quantidade de água exatamente igual à capacidade
    r = max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Limite superior de capacidade (10) com água um acima da capacidade (duas descidas)
    r = max_fill([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 10)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/fronteira] Capacidade 2 com número ímpar de unidades em um poço, testando o arredondamento para cima
    r = max_fill([[1, 1, 1, 0]], 2)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/fronteira] Grid com uma única linha de muitos poços, cada um com 1 unidade e capacidade 1
    r = max_fill([[1, 0, 1, 0, 1, 0, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/fronteira] Grid com uma única coluna (várias linhas com um elemento), capacidade 1
    r = max_fill([[1], [0], [1], [1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c20_r1():
    # [R1/invalida] Capacidade acima do limite máximo (11), fora do intervalo permitido
    r = max_fill([[1, 1]], 11)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] Grid com linhas de tamanhos diferentes, violando a restrição de retangularidade
    r = max_fill([[1, 0, 1], [1, 1]], 1)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c22_r1():
    # [R1/invalida] Grid vazio, violando a restrição de pelo menos uma linha
    r = max_fill([], 1)
    assert type(r).__name__ == 'int'
    assert r == 0
