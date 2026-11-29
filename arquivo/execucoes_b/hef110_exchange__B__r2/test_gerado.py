"""Testes gerados pela condição B (agente) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lst1 já contém apenas pares na primeira posição de troca; lst2 possui pares suficientes para trocar os ímpares de lst1; deve retornar YES
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 não possui pares suficientes para substituir os ímpares de lst1; deve retornar NO
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 já contém apenas números pares; nenhuma troca é necessária; deve retornar YES
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 possui ímpares e lst2 contém pares em quantidade suficiente para substituí-los; deve retornar YES
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 possui ímpares e lst2 não contém nenhum par; não há como tornar lst1 composta só por pares; deve retornar NO
    assert exchange([1, 3], [1, 3]) == 'NO'


def test_c6_r1():
    # [R1/normal] lst2 possui pares em quantidade igual ao número de ímpares de lst1; a troca é possível; deve retornar YES
    assert exchange([1, 3, 5], [2, 4, 6]) == 'YES'


def test_c7_r1():
    # [R1/normal] lst2 possui menos pares do que o número de ímpares de lst1; a troca é impossível; deve retornar NO
    assert exchange([1, 3, 5], [2, 1, 1]) == 'NO'


def test_c8_r1():
    # [R1/fronteira] Listas de um único elemento: lst1 ímpar e lst2 par; a troca de um elemento torna lst1 par; deve retornar YES
    assert exchange([1], [2]) == 'YES'


def test_c9_r1():
    # [R1/fronteira] Listas de um único elemento: lst1 ímpar e lst2 ímpar; não há troca possível que torne lst1 par; deve retornar NO
    assert exchange([1], [3]) == 'NO'


def test_c10_r1():
    # [R1/fronteira] Listas de um único elemento, ambas pares; lst1 já é composta só por pares; deve retornar YES
    assert exchange([2], [4]) == 'YES'


def test_c11_r1():
    # [R1/normal] Não há limite de elementos trocados: lst2 contém pares suficientes mesmo que estejam em posições variadas; deve retornar YES
    assert exchange([1, 3, 5, 7], [9, 2, 8, 4, 6]) == 'YES'


def test_c12_r1():
    # [R1/normal] Quantidade de pares em lst2 é exatamente igual à de ímpares em lst1 com números grandes; deve retornar YES
    assert exchange([101, 203], [1000, 2000]) == 'YES'


def test_c13_r1():
    # [R1/normal] Números negativos: -1 é ímpar e -2 é par; a troca é possível; deve retornar YES
    assert exchange([-1, -3], [-2, -4]) == 'YES'


def test_c14_r1():
    # [R1/normal] Números negativos sem pares suficientes em lst2; deve retornar NO
    assert exchange([-1, -3], [-5, -7]) == 'NO'


def test_c15_r1():
    # [R1/normal] Zero é par; lst1 com ímpares e lst2 contendo zero em quantidade suficiente; deve retornar YES
    assert exchange([1, 3], [0, 0]) == 'YES'


def test_c16_r1():
    # [R1/normal] lst1 com paridade mista e lst2 com ímpares apenas; deve retornar NO
    assert exchange([2, 1], [3, 5]) == 'NO'


def test_c17_r1():
    # [R1/normal] Listas com elementos repetidos; lst2 possui pares suficientes repetidos; deve retornar YES
    assert exchange([1, 1, 1], [2, 2, 2]) == 'YES'


def test_c18_r1():
    # [R1/normal] lst1 com ímpares e lst2 com pares em quantidade insuficiente por uma unidade; deve retornar NO
    assert exchange([1, 3, 5], [2, 4]) == 'NO'


def test_c19_r1():
    # [R1/normal] lst1 e lst2 de tamanhos diferentes, com pares suficientes em lst2; deve retornar YES
    assert exchange([1, 3], [2, 4, 6, 8]) == 'YES'
