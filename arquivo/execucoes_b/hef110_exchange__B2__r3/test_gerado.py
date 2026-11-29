"""Testes gerados pela condição B2 (agente v2) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: listas iguais com ímpares e pares trocáveis, lst2 contém pares suficientes
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 não possui pares suficientes para substituir os ímpares de lst1
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 já contém apenas pares; deve ser YES independentemente de lst2
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 com um único ímpar e lst2 com um par: troca possível
    assert exchange([1], [2]) == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 com um único ímpar e lst2 apenas com ímpares: troca impossível
    assert exchange([1], [3]) == 'NO'


def test_c6_r1():
    # [R1/normal] lst1 com dois ímpares e lst2 com apenas um par: não há pares suficientes
    assert exchange([1, 3], [2, 5]) == 'NO'


def test_c7_r1():
    # [R1/normal] lst1 com dois ímpares e lst2 com dois pares: troca possível
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c8_r1():
    # [R1/normal] Número de pares em lst2 excede o necessário; ainda deve ser YES
    assert exchange([1, 3], [2, 4, 6, 8]) == 'YES'


def test_c9_r1():
    # [R1/normal] lst1 com ímpares e lst2 sem nenhum par: NO
    assert exchange([1, 2], [3, 5, 7]) == 'NO'


def test_c10_r1():
    # [R1/normal] lst1 com um par e um ímpar; lst2 com um par: YES
    assert exchange([2, 3], [4]) == 'YES'


def test_c11_r1():
    # [R1/normal] Listas de tamanhos diferentes, lst2 com pares suficientes para os ímpares de lst1
    assert exchange([1, 3, 5, 7], [2, 4, 6, 8, 10]) == 'YES'


def test_c12_r1():
    # [R1/normal] Listas de tamanhos diferentes, lst2 sem pares suficientes
    assert exchange([1, 3, 5, 7], [2, 4, 9]) == 'NO'


def test_c13_r1():
    # [R1/normal] Zero é número par; lst1 com ímpar e lst2 com zero: YES
    assert exchange([1], [0]) == 'YES'


def test_c14_r1():
    # [R1/normal] Números negativos pares em lst2 são pares e podem ser trocados: YES
    assert exchange([1, 3], [-2, -4]) == 'YES'


def test_c15_r1():
    # [R1/normal] Números negativos ímpares em lst2 não servem para substituir: NO
    assert exchange([1, 3], [-1, -3]) == 'NO'


def test_c16_r1():
    # [R1/normal] Números grandes pares e ímpares em lst1 e lst2 com pares suficientes: YES
    assert exchange([1000001, 999999], [1000000, 2000000]) == 'YES'


def test_c17_r1():
    # [R1/fronteira] Limite: quantidade de pares em lst2 exatamente igual à de ímpares em lst1 (lado positivo)
    assert exchange([1, 3, 5], [2, 4, 6]) == 'YES'


def test_c18_r1():
    # [R1/fronteira] Limite: quantidade de pares em lst2 uma unidade abaixo da de ímpares em lst1 (lado negativo)
    assert exchange([1, 3, 5], [2, 4, 7]) == 'NO'


def test_c19_r1():
    # [R1/fronteira] Limite: lst1 com um único elemento par, lst2 com apenas ímpares: YES (nada a trocar)
    assert exchange([2], [1]) == 'YES'


def test_c20_r1():
    # [R1/fronteira] Limite: lst1 com um único ímpar e lst2 com um único ímpar: NO
    assert exchange([7], [9]) == 'NO'


def test_c21_r1():
    # [R1/normal] Ordem dos elementos não importa: pares necessários espalhados em lst2
    assert exchange([5, 7, 2], [3, 8, 1]) == 'YES'


def test_c22_r1():
    # [R1/normal] Muitos ímpares em lst1 e lst2 vazia de pares: NO
    assert exchange([1, 3, 5, 7, 9], [1, 3, 5, 7, 9]) == 'NO'
