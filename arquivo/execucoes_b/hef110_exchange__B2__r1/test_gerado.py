"""Testes gerados pela condição B2 (agente v2) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: listas idênticas com elementos ímpares trocáveis por pares em lst2 retorna YES
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 sem pares suficientes para cobrir os ímpares de lst1 retorna NO
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 já contém apenas pares; nenhuma troca é necessária, retorna YES
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 todos ímpares e lst2 todos pares: troca total possível, retorna YES
    assert exchange([1, 3, 5], [2, 4, 6]) == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 todos ímpares e lst2 todos ímpares: não há pares para trocar, retorna NO
    assert exchange([1, 3, 5], [7, 9, 11]) == 'NO'


def test_c6_r1():
    # [R1/normal] Quantidade de ímpares em lst1 igual à de pares em lst2 (troca exata), retorna YES
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c7_r1():
    # [R1/normal] Há menos pares em lst2 do que ímpares em lst1, retorna NO
    assert exchange([1, 3, 5], [2, 7]) == 'NO'


def test_c8_r1():
    # [R1/normal] Pares extras em lst2 além do necessário não impedem a troca, retorna YES
    assert exchange([1, 3], [2, 4, 6, 8]) == 'YES'


def test_c9_r1():
    # [R1/normal] Troca não depende da posição dos elementos em lst2, retorna YES
    assert exchange([1, 3, 4], [5, 7, 2]) == 'YES'


def test_c10_r1():
    # [R1/normal] Um único ímpar em lst1 e um único par em lst2, retorna YES
    assert exchange([1], [2]) == 'YES'


def test_c11_r1():
    # [R1/normal] Um único ímpar em lst1 e lst2 sem pares, retorna NO
    assert exchange([1], [3]) == 'NO'


def test_c12_r1():
    # [R1/fronteira] Lista de tamanho um com elemento par em lst1, retorna YES
    assert exchange([2], [1]) == 'YES'


def test_c13_r1():
    # [R1/fronteira] Lista de tamanho um com elemento ímpar em lst1 e par em lst2, retorna YES
    assert exchange([5], [4]) == 'YES'


def test_c14_r1():
    # [R1/fronteira] Lista de tamanho um com elemento ímpar em lst1 e ímpar em lst2, retorna NO
    assert exchange([5], [7]) == 'NO'


def test_c15_r1():
    # [R1/fronteira] Zero é par: lst1 de zeros já é válida, retorna YES
    assert exchange([0, 0], [1, 3]) == 'YES'


def test_c16_r1():
    # [R1/fronteira] Números negativos ímpares devem ser trocados, retorna YES com par disponível
    assert exchange([-1, -3], [-2, 4]) == 'YES'


def test_c17_r1():
    # [R1/fronteira] Negativos ímpares sem pares disponíveis em lst2, retorna NO
    assert exchange([-1, -3], [-5, -7]) == 'NO'


def test_c18_r1():
    # [R1/fronteira] Valores grandes pares e ímpares, retorna YES quando há troca suficiente
    assert exchange([1000001, 999999], [1000000, 2]) == 'YES'


def test_c19_r1():
    # [R1/normal] lst1 com ímpares em posições mistas e lst2 com pares suficientes, retorna YES
    assert exchange([2, 1, 4, 3, 6], [8, 10]) == 'YES'


def test_c20_r1():
    # [R1/normal] lst1 com um ímpar a mais que os pares disponíveis em lst2, retorna NO
    assert exchange([1, 3, 5, 2], [4, 6]) == 'NO'


def test_c21_r1():
    # [R1/normal] lst2 com ímpares e pares misturados, somente pares contam para a troca, retorna YES
    assert exchange([1, 3], [1, 2, 3, 4]) == 'YES'


def test_c22_r1():
    # [R1/normal] lst1 vazia não é entrada válida; sem exceção definida nas regras, caso omitido
    assert exchange([1], [2]) == 'YES'
