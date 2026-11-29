"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: mistura de negativos e positivo, k igual ao tamanho do array
    r = maximum([-3, -4, 5], 3)
    assert type(r).__name__ == 'list'
    assert r == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: valores repetidos no topo
    r = maximum([4, -4, 4], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 deve retornar apenas o maior elemento, mesmo com duplicatas
    r = maximum([-3, 2, 1, 2, -1, -2, 1], 1)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c4_r1():
    # [R1/normal] Array desordenado com positivos e negativos, k intermediário; resultado deve estar ordenado crescentemente
    r = maximum([5, 1, 4, 2, 3], 3)
    assert type(r).__name__ == 'list'
    assert r == [3, 4, 5]


def test_c5_r1():
    # [R1/normal] Array já ordenado de forma crescente; os k maiores devem ser retornados ordenados
    r = maximum([1, 2, 3, 4, 5], 2)
    assert type(r).__name__ == 'list'
    assert r == [4, 5]


def test_c6_r1():
    # [R1/normal] Array ordenado de forma decrescente; a saída ainda deve ser ordenada crescentemente
    r = maximum([9, 7, 5, 3, 1], 3)
    assert type(r).__name__ == 'list'
    assert r == [5, 7, 9]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos; os k maiores (menos negativos) devem ser retornados
    r = maximum([-10, -20, -5, -1], 2)
    assert type(r).__name__ == 'list'
    assert r == [-5, -1]


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais; a saída deve conter k cópias do valor
    r = maximum([7, 7, 7, 7], 3)
    assert type(r).__name__ == 'list'
    assert r == [7, 7, 7]


def test_c9_r1():
    # [R1/normal] Elemento único no array com k=1
    r = maximum([42], 1)
    assert type(r).__name__ == 'list'
    assert r == [42]


def test_c10_r1():
    # [R1/normal] Array com valores repetidos, k menor que o tamanho; verifica a contagem de ocorrências
    r = maximum([2, 2, 1, 3, 3, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 3, 3]


def test_c11_r1():
    # [R1/normal] Valores extremos do domínio [-1000, 1000] misturados
    r = maximum([1000, -1000, 0, 999, -999], 2)
    assert type(r).__name__ == 'list'
    assert r == [999, 1000]


def test_c12_r1():
    # [R1/fronteira] Limite inferior de k: k=0 deve retornar lista vazia (0 <= k)
    r = maximum([3, 1, 2], 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Limite superior de k: k=len(arr) deve retornar o array inteiro ordenado
    r = maximum([3, 1, 2], 3)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c14_r1():
    # [R1/fronteira] k um a menos que o tamanho do array (lado interno do limite superior)
    r = maximum([3, 1, 2], 2)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c15_r1():
    # [R1/fronteira] k um acima do limite inicial (k=1 com array de um elemento, lado interno)
    r = maximum([5], 1)
    assert type(r).__name__ == 'list'
    assert r == [5]


def test_c16_r1():
    # [R1/fronteira] Array de tamanho mínimo com k=0 (combinação dos dois limites)
    r = maximum([5], 0)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/fronteira] Valores de borda do domínio de elementos, -1000 e 1000 juntos com k=2
    r = maximum([-1000, 1000], 2)
    assert type(r).__name__ == 'list'
    assert r == [-1000, 1000]


def test_c18_r1():
    # [R1/fronteira] Array com comprimento intermediário e k=len(arr) com negativos
    r = maximum([-1, -2, -3, -4], 4)
    assert type(r).__name__ == 'list'
    assert r == [-4, -3, -2, -1]


def test_c19_r1():
    # [R1/invalida] k acima de len(arr) está fora da restrição 3 (0 <= k <= len(arr))
    r = maximum([1, 2, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 2, 3]


def test_c20_r1():
    # [R1/invalida] k negativo está fora da restrição 3 (0 <= k)
    r = maximum([1, 2, 3], -1)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]
