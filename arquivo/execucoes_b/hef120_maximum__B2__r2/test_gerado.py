"""Testes gerados pela condição B2 (agente v2) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: maiores 3 números de [-3,-4,5] em ordem crescente
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: duplicatas são mantidas
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: retorna apenas o maior elemento quando k=1
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/normal] Array desordenado com k=2 retorna os dois maiores em ordem crescente
    assert maximum([1, 5, 3, 9, 7], 2) == [7, 9]


def test_c5_r1():
    # [R1/normal] Array já ordenado crescentemente, k=3
    assert maximum([1, 2, 3, 4, 5], 3) == [3, 4, 5]


def test_c6_r1():
    # [R1/normal] Array em ordem decrescente, k=3: resultado ainda crescente
    assert maximum([9, 8, 7, 6, 5], 3) == [7, 8, 9]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos, k=2
    assert maximum([-10, -20, -5, -1], 2) == [-5, -1]


def test_c8_r1():
    # [R1/normal] Elementos repetidos em múltiplas posições, k=4
    assert maximum([2, 2, 1, 2, 3, 3], 4) == [2, 2, 3, 3]


def test_c9_r1():
    # [R1/normal] Valores extremos do intervalo [-1000,1000] com k=2
    assert maximum([1000, -1000, 0, 999], 2) == [999, 1000]


def test_c10_r1():
    # [R1/normal] Array com um único elemento e k=1
    assert maximum([42], 1) == [42]


def test_c11_r1():
    # [R1/normal] Todos os elementos iguais, k=3
    assert maximum([7, 7, 7, 7], 3) == [7, 7, 7]


def test_c12_r1():
    # [R1/normal] k igual ao tamanho do array: retorna o array inteiro ordenado
    assert maximum([3, -1, 2], 3) == [-1, 2, 3]


def test_c13_r1():
    # [R1/normal] Elemento máximo na primeira posição, k=2
    assert maximum([10, 1, 2, 3], 2) == [3, 10]


def test_c14_r1():
    # [R1/normal] Elemento máximo na última posição, k=1
    assert maximum([1, 2, 3, 100], 1) == [100]


def test_c15_r1():
    # [R1/normal] Array maior com valores mistos, k=5
    assert maximum([5, -2, 8, 0, 3, -7, 6, 1], 5) == [1, 3, 5, 6, 8]


def test_c16_r1():
    # [R1/normal] Array com zeros e negativos, k=3
    assert maximum([0, -1, 0, -2, 4], 3) == [0, 0, 4]


def test_c17_r1():
    # [R1/fronteira] Limite inferior de k: k=0 retorna lista vazia
    assert maximum([1, 2, 3], 0) == []


def test_c18_r1():
    # [R1/fronteira] Limite superior de k: k=len(arr) com array de tamanho 1
    assert maximum([-5], 1) == [-5]


def test_c19_r1():
    # [R1/fronteira] Logo abaixo do limite superior: k=len(arr)-1
    assert maximum([4, 1, 3, 2], 3) == [2, 3, 4]


def test_c23_r1():
    # [R1/fronteira] Valor mínimo permitido (-1000) em array com k=1
    assert maximum([-1000, -999], 1) == [-999]


def test_c24_r1():
    # [R1/fronteira] Valor máximo permitido (1000) em array com k=1
    assert maximum([1000, 999], 1) == [1000]


def test_c25_r1():
    # [R1/invalida] k maior que len(arr) viola a restrição 0 <= k <= len(arr) da regra R1
    with pytest.raises(ValueError):
        maximum([1, 2], 3)


def test_c26_r1():
    # [R1/invalida] k negativo viola a restrição 0 <= k da regra R1
    with pytest.raises(ValueError):
        maximum([1, 2, 3], -1)
