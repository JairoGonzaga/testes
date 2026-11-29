"""Testes gerados pela condição B2 (agente v2) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: listas iguais com ímpares e pares; é possível trocar os ímpares de lst1 por pares de lst2
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 não tem pares suficientes para substituir os ímpares de lst1
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 já contém apenas pares; não há necessidade de troca
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 com um único ímpar e lst2 com um par suficiente para substituí-lo
    assert exchange([1, 2], [4, 3]) == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 com um ímpar e lst2 sem nenhum par: impossível tornar lst1 apenas pares
    assert exchange([1, 2], [3, 5]) == 'NO'


def test_c6_r1():
    # [R1/normal] lst1 com dois ímpares e lst2 com apenas um par: quantidade de pares insuficiente
    assert exchange([1, 3, 2], [4, 1, 5]) == 'NO'


def test_c7_r1():
    # [R1/normal] lst1 com dois ímpares e lst2 com dois pares: troca possível
    assert exchange([1, 3, 2], [4, 6, 5]) == 'YES'


def test_c8_r1():
    # [R1/normal] Não há limite de elementos trocados: muitos ímpares em lst1 podem ser todos substituídos por pares de lst2
    assert exchange([1, 3, 5, 7, 9], [2, 4, 6, 8, 10]) == 'YES'


def test_c9_r1():
    # [R1/normal] lst2 contém apenas ímpares, mas lst1 já é toda par: resposta YES
    assert exchange([2, 4], [1, 3]) == 'YES'


def test_c10_r1():
    # [R1/normal] Número de pares em lst2 exatamente igual ao número de ímpares em lst1
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c11_r1():
    # [R1/normal] Número de pares em lst2 uma unidade abaixo do número de ímpares em lst1
    assert exchange([1, 3], [2, 5]) == 'NO'


def test_c12_r1():
    # [R1/normal] Zero é par; lst2 contém zero como único par disponível para um ímpar de lst1
    assert exchange([7], [0]) == 'YES'


def test_c13_r1():
    # [R1/normal] Números negativos pares são pares; devem ser aceitos para substituir ímpares negativos
    assert exchange([-3, -5], [-2, -4]) == 'YES'


def test_c14_r1():
    # [R1/normal] Números negativos ímpares em lst2 não servem como substitutos de ímpares em lst1
    assert exchange([1], [-1, -3]) == 'NO'


def test_c15_r1():
    # [R1/fronteira] Listas com um único elemento par cada: lst1 já é toda par
    assert exchange([2], [4]) == 'YES'


def test_c16_r1():
    # [R1/fronteira] Listas com um único elemento: lst1 ímpar e lst2 ímpar, sem par disponível
    assert exchange([1], [3]) == 'NO'


def test_c17_r1():
    # [R1/fronteira] Listas com um único elemento: lst1 ímpar e lst2 par
    assert exchange([1], [2]) == 'YES'


def test_c18_r1():
    # [R1/fronteira] Limite de pares: um ímpar extra em lst1 não coberto pelos pares de lst2 (ímpares em lst1 = 3, pares em lst2 = 2)
    assert exchange([1, 3, 5, 6], [2, 4, 7, 9]) == 'NO'


def test_c19_r1():
    # [R1/fronteira] Limite de pares: exatamente tantos pares em lst2 quanto ímpares em lst1 (3 e 3)
    assert exchange([1, 3, 5, 6], [2, 4, 8, 9]) == 'YES'


def test_c20_r1():
    # [R1/fronteira] Limite de tamanho: lst1 e lst2 com tamanhos diferentes, lst2 maior e com pares suficientes
    assert exchange([1, 3], [2, 4, 6, 8]) == 'YES'


def test_c21_r1():
    # [R1/fronteira] Limite de tamanho: lst2 menor que lst1, com menos pares do que ímpares em lst1
    assert exchange([1, 3, 5], [2]) == 'NO'


def test_c22_r1():
    # [R1/normal] Listas grandes com pares suficientes em lst2 para todos os ímpares de lst1
    assert exchange([1, 3, 5, 7, 9, 11, 13, 15, 17, 19], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 'YES'


def test_c23_r1():
    # [R1/normal] Pares repetidos em lst2 podem ser reutilizados? A regra de troca permite trocar elementos; a quantidade de pares disponíveis em lst2 é o critério
    assert exchange([1, 3, 5], [2, 2, 2]) == 'YES'


def test_c24_r1():
    # [R1/normal] Pares em lst1 são irrelevantes; apenas ímpares precisam ser cobertos
    assert exchange([2, 4, 1], [6, 3, 8]) == 'YES'


def test_c25_r1():
    # [R1/normal] Valores grandes pares e ímpares
    assert exchange([999999, 100], [1000000, 3]) == 'YES'
