"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mistura de negativos e positivos, k igual ao tamanho do array
    r = maximum([-3, -4, 5], 3)
    assert type(r).__name__ == 'list'
    assert r == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: valores repetidos no topo
    r = maximum([4, -4, 4], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 retorna o maior elemento, com duplicata presente
    r = maximum([-3, 2, 1, 2, -1, -2, 1], 1)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Array desordenado com k intermediário, verifica seleção dos k maiores
    r = maximum([5, 1, 9, 3, 7], 3)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9]


def test_c5_r1():
    # [R1/normal] Array já ordenado crescente, k=2 deve pegar os dois últimos
    r = maximum([1, 2, 3, 4, 5], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c6_r1():
    # [R1/normal] Array ordenado decrescente, k=2 deve pegar os dois maiores
    r = maximum([5, 4, 3, 2, 1], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos, verifica escolha dos menos negativos
    r = maximum([-10, -20, -5, -1], 2)
    assert type(r).__name__ == 'list'
    assert r == [-5, -1]


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais, k=3
    r = maximum([7, 7, 7, 7], 3)
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7]


def test_c9_r1():
    # [R1/normal] Array com zeros e valores positivos e negativos, k=2
    r = maximum([0, -1, 3, 0, 2], 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c10_r1():
    # [R1/normal] Array com um único elemento e k=1
    r = maximum([42], 1)
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c11_r1():
    # [R1/normal] Valores extremos do domínio -1000 e 1000 juntos
    r = maximum([-1000, 1000, 0], 2)
    assert type(r).__name__ == 'list'
    assert r == [0, 1000]


def test_c12_r1():
    # [R1/fronteira] k=0 (limite inferior de k); retorna lista vazia
    r = maximum([3, 1, 2], 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] k igual a len(arr) (limite superior de k); retorna o array ordenado
    r = maximum([3, 1, 2], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c14_r1():
    # [R1/fronteira] k = len(arr) - 1, um a menos que o limite superior
    r = maximum([3, 1, 2, 5], 3)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c15_r1():
    # [R1/fronteira] k = 1 com array de um elemento (k e tamanho mínimos)
    r = maximum([-8], 1)
    assert type(r).__name__ == 'list'
    assert r == [-8]


def test_c16_r1():
    # [R1/fronteira] Array de tamanho 2 com k=1, menor caso não trivial
    r = maximum([9, 4], 1)
    assert type(r).__name__ == 'list'
    assert r == [9]


def test_c17_r1():
    # [R1/fronteira] Valor mínimo permitido -1000 presente junto a outros, k=1 não o escolhe
    r = maximum([-1000, -999], 1)
    assert type(r).__name__ == 'list'
    assert r == [-999]


def test_c18_r1():
    # [R1/fronteira] Valor máximo permitido 1000 com duplicatas, k=2
    r = maximum([1000, 1000, -1000], 2)
    assert type(r).__name__ == 'list'
    assert r == [1000, 1000]


def test_c19_r1():
    # [R1/normal] Passagem por kwargs dos argumentos arr e k
    r = maximum(arr=[2, 8, 4], k=2)
    assert type(r).__name__ == 'list'
    assert r == [4, 8]


def test_c20_r1():
    # [R1/fronteira] Elementos repetidos com k menor que o número de repetições do máximo
    r = maximum([6, 6, 6, 1], 2)
    assert type(r).__name__ == 'list'
    assert r == [6, 6]


def test_c21_r1():
    # [R1/invalida] k maior que len(arr), fora do intervalo 0 <= k <= len(arr)
    r = maximum([1, 2], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c22_r1():
    # [R1/invalida] k negativo, fora do intervalo 0 <= k <= len(arr)
    r = maximum([1, 2, 3], -1)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]
