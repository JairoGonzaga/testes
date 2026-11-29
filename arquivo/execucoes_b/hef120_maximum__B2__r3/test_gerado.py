"""Testes gerados pela condição B2 (agente v2) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: k igual ao tamanho do array, retorna todos os elementos ordenados
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: valores repetidos entram na saída
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 retorna apenas o maior elemento
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/normal] Seleciona os k maiores (não os primeiros) e devolve ordenado crescente
    assert maximum([1, 9, 3, 7, 5], 3) == [5, 7, 9]


def test_c5_r1():
    # [R1/normal] Array já ordenado crescente, k menor que o tamanho
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_c6_r1():
    # [R1/normal] Array em ordem decrescente, k=2
    assert maximum([5, 4, 3, 2, 1], 2) == [4, 5]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos; os k maiores são os de valor mais próximo de zero
    assert maximum([-10, -20, -5, -7], 2) == [-7, -5]


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais; saída contém k repetições
    assert maximum([7, 7, 7, 7], 3) == [7, 7, 7]


def test_c9_r1():
    # [R1/normal] Elementos com valores extremos do intervalo [-1000, 1000]
    assert maximum([-1000, 1000, 0, 999, -999], 3) == [0, 999, 1000]


def test_c10_r1():
    # [R1/normal] Array com um único elemento e k=1
    assert maximum([42], 1) == [42]


def test_c11_r1():
    # [R1/normal] Array com elementos positivos e negativos misturados, k=4 de 6
    assert maximum([3, -1, 8, -6, 2, 0], 4) == [0, 2, 3, 8]


def test_c12_r1():
    # [R1/normal] Maior valor duplicado com k=2 deve retornar as duas ocorrências
    assert maximum([1, 5, 5, 2], 2) == [5, 5]


def test_c14_r1():
    # [R1/fronteira] Limite inferior de k (k=0) retorna lista vazia
    assert maximum([3, 1, 2], 0) == []


def test_c15_r1():
    # [R1/fronteira] Limite superior de k (k=len(arr)) retorna o array inteiro ordenado
    assert maximum([9, -2, 4, 0], 4) == [-2, 0, 4, 9]


def test_c16_r1():
    # [R1/fronteira] k um a menos que o tamanho do array
    assert maximum([9, -2, 4, 0], 3) == [0, 4, 9]


def test_c17_r1():
    # [R1/fronteira] k=0 com array de um elemento
    assert maximum([5], 0) == []


def test_c19_r1():
    # [R1/fronteira] Valores-limite do intervalo de elementos com k=2
    assert maximum([-1000, 1000], 2) == [-1000, 1000]


def test_c20_r1():
    # [R1/invalida] k maior que o tamanho do array viola a restrição 0 <= k <= len(arr)
    with pytest.raises(ValueError):
        maximum([1, 2], 3)


def test_c21_r1():
    # [R1/invalida] k negativo viola a restrição 0 <= k
    with pytest.raises(ValueError):
        maximum([1, 2, 3], -1)


def test_c20_2_r1():
    # [R1/normal] Array com elementos negativos e positivos, k=1 retorna apenas o maior valor (negativo ausente)
    assert maximum([-8, -3, -9], 1) == [-3]


def test_c21_2_r1():
    # [R1/normal] k=2 com zeros e valores repetidos misturados ao maior valor
    assert maximum([0, 0, 6, 6, 1], 2) == [6, 6]


def test_c22_r1():
    # [R1/normal] Array com 2 elementos e k=2 retorna ambos ordenados a partir de ordem decrescente
    assert maximum([10, -10], 2) == [-10, 10]


def test_c23_r1():
    # [R1/fronteira] k=1 com array de dois elementos iguais ao limite inferior do intervalo
    assert maximum([-1000, -1000], 1) == [-1000]


def test_c24_r1():
    # [R1/fronteira] k=0 com array que contém o valor limite superior 1000
    assert maximum([1000, -1000], 0) == []


def test_c25_r1():
    # [R1/fronteira] k=len(arr) com array de um único elemento no limite inferior do intervalo
    assert maximum([-1000], 1) == [-1000]


def test_c26_r1():
    # [R1/invalida] k maior que len(arr) com array vazio: viola 0 <= k <= len(arr)
    with pytest.raises(ValueError):
        maximum([], 1)
