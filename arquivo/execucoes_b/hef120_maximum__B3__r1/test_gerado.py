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
    # [R1/normal] Exemplo 3 da docstring: k=1 com maximo repetido no array
    r = maximum([-3, 2, 1, 2, -1, -2, 1], 1)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Array desordenado com k menor que o tamanho, verifica ordenacao crescente do resultado
    r = maximum([5, 1, 9, 3, 7], 3)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9]


def test_c5_r1():
    # [R1/normal] Array ja ordenado em ordem crescente
    r = maximum([1, 2, 3, 4, 5], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c6_r1():
    # [R1/normal] Array ordenado em ordem decrescente
    r = maximum([5, 4, 3, 2, 1], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos, selecao dos k maiores (menos negativos)
    r = maximum([-10, -5, -7, -1], 2)
    assert type(r).__name__ == 'list'
    assert r == [-5, -1]


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais
    r = maximum([7, 7, 7, 7], 3)
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7]


def test_c9_r1():
    # [R1/normal] Elemento unico com k=1
    r = maximum([42], 1)
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c10_r1():
    # [R1/normal] Maximos e minimos absolutos do intervalo permitido
    r = maximum([-1000, 1000, 0], 2)
    assert type(r).__name__ == 'list'
    assert r == [0, 1000]


def test_c11_r1():
    # [R1/normal] Duplicatas do maior valor com k maior que a quantidade de ocorrencias
    r = maximum([3, 9, 9, 1], 3)
    assert type(r).__name__ == 'list'
    assert r == [3, 9, 9]


def test_c12_r1():
    # [R1/normal] Zeros misturados com positivos e negativos
    r = maximum([0, -2, 0, 3, -1], 3)
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 3]


def test_c13_r1():
    # [R1/fronteira] Limite inferior de k: k=0 deve produzir lista vazia
    r = maximum([1, 2, 3], 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Limite superior de k: k igual a len(arr)
    r = maximum([2, -1, 4], 3)
    assert type(r).__name__ == 'list'
    assert r == [-1, 2, 4]


def test_c15_r1():
    # [R1/fronteira] k um a menos que o tamanho do array
    r = maximum([2, -1, 4], 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 4]


def test_c16_r1():
    # [R1/fronteira] k um a mais que zero, menor caso nao vazio
    r = maximum([8, 3], 1)
    assert type(r).__name__ == 'list'
    assert r == [8]


def test_c17_r1():
    # [R1/fronteira] Array de tamanho minimo 1 com k=0
    r = maximum([5], 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/fronteira] Valores extremos -1000 e 1000 com k=1
    r = maximum([-1000, 1000], 1)
    assert type(r).__name__ == 'list'
    assert r == [1000]


def test_c19_r1():
    # [R1/invalida] k maior que len(arr), fora do intervalo 0 <= k <= len(arr)
    r = maximum([1, 2], 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 2]


def test_c20_r1():
    # [R1/invalida] k negativo, fora do intervalo 0 <= k <= len(arr)
    r = maximum([1, 2, 3], -1)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c21_r1():
    # [R1/normal] Passagem de k como argumento nomeado
    r = maximum([10, 20, 30], k=2)
    assert type(r).__name__ == 'list'
    assert r == [20, 30]


def test_c22_r1():
    # [R1/normal] Array com mais elementos e k intermediario
    r = maximum([12, -3, 7, 0, 7, 5, -8, 2], 4)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 7, 12]
