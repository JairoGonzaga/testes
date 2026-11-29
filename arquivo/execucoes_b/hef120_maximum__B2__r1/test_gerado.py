"""Testes gerados pela condição B2 (agente v2) para hef120_maximum."""

import math

import pytest

from alvo import maximum


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: k igual ao tamanho do array, retorna todos os elementos ordenados
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: valores repetidos devem ser preservados
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_c3_r1():
    # [R1/normal] Exemplo 3 da docstring: k=1 retorna o maior elemento como lista de tamanho 1
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_c4_r1():
    # [R1/normal] Os k maiores de um array desordenado devem sair em ordem crescente
    assert maximum([10, 1, 7, 3, 9, 2], 3) == [7, 9, 10]


def test_c5_r1():
    # [R1/normal] Array já ordenado em ordem crescente, k menor que o tamanho
    assert maximum([1, 2, 3, 4, 5], 2) == [4, 5]


def test_c6_r1():
    # [R1/normal] Array em ordem decrescente, k menor que o tamanho
    assert maximum([9, 7, 5, 3, 1], 3) == [5, 7, 9]


def test_c7_r1():
    # [R1/normal] Todos os elementos negativos: os k maiores (menos negativos) são retornados
    assert maximum([-10, -5, -20, -1], 2) == [-5, -1]


def test_c8_r1():
    # [R1/normal] Mistura de negativos e positivos com k=2
    assert maximum([-1000, 500, -3, 0, 1000], 2) == [500, 1000]


def test_c9_r1():
    # [R1/normal] Todos os elementos iguais, k menor que o tamanho
    assert maximum([7, 7, 7, 7], 2) == [7, 7]


def test_c10_r1():
    # [R1/normal] Valores repetidos na faixa dos k maiores devem aparecer múltiplas vezes
    assert maximum([5, 1, 5, 3, 5, 2], 3) == [5, 5, 5]


def test_c11_r1():
    # [R1/normal] Array com um único elemento e k=1
    assert maximum([42], 1) == [42]


def test_c12_r1():
    # [R1/normal] Elementos nos extremos do intervalo permitido [-1000, 1000]
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_c13_r1():
    # [R1/normal] k igual ao tamanho com array desordenado contendo negativos
    assert maximum([3, -2, 0, -7], 4) == [-7, -2, 0, 3]


def test_c16_r1():
    # [R1/fronteira] Fronteira inferior de k: k=0 retorna lista vazia
    assert maximum([1, 2, 3], 0) == []


def test_c17_r1():
    # [R1/fronteira] Fronteira superior de k: k=len(arr) com array de tamanho 1
    assert maximum([-5], 1) == [-5]


def test_c18_r1():
    # [R1/fronteira] Logo acima da fronteira inferior: k=1 com array de tamanho 2
    assert maximum([8, 3], 1) == [8]


def test_c19_r1():
    # [R1/fronteira] Logo abaixo da fronteira superior: k=len(arr)-1
    assert maximum([4, 1, 9, 2], 3) == [2, 4, 9]


def test_c20_r1():
    # [R1/fronteira] k=0 com array de elementos negativos ainda retorna lista vazia
    assert maximum([-1000, -1], 0) == []


def test_c21_r1():
    # [R1/normal] Array em ordem decrescente com k menor que o tamanho, verificando a ordenação crescente do resultado
    assert maximum([6, 4, 2], 2) == [4, 6]


def test_c22_r1():
    # [R1/fronteira] Fronteira inferior de k com array de tamanho 1: k=0 retorna lista vazia
    assert maximum([15], 0) == []


def test_c23_r1():
    # [R1/fronteira] Array com todos os elementos no limite inferior -1000, k=len(arr)
    assert maximum([-1000, -1000, -1000], 3) == [-1000, -1000, -1000]


def test_c24_r1():
    # [R1/fronteira] Array com todos os elementos no limite superior 1000, k menor que o tamanho
    assert maximum([1000, 1000, 1000, 1000], 1) == [1000]


def test_c25_r1():
    # [R1/normal] Duplicatas que ocupam a fronteira entre os k maiores e os demais: apenas o valor repetido é selecionado
    assert maximum([2, 9, 9, 5, 9, 1], 2) == [9, 9]


def test_c26_r1():
    # [R1/normal] Array de tamanho 2 com k=2 e elementos de sinais opostos
    assert maximum([-1, 1], 2) == [-1, 1]
