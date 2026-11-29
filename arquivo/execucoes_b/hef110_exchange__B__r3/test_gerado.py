"""Testes gerados pela condição B (agente) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lst1 já contém apenas pares sem necessidade de troca, retorna YES
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 não possui pares suficientes para substituir os ímpares de lst1, retorna NO
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 tem ímpares e lst2 tem pares suficientes para trocá-los; sem limite de trocas, retorna YES
    assert exchange([1, 3], [2, 4]) == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 possui um ímpar e lst2 não possui nenhum par, retorna NO
    assert exchange([1, 2], [1, 3]) == 'NO'


def test_c5_r1():
    # [R1/fronteira] lst1 com um único elemento par e lst2 com um único elemento ímpar: não há necessidade de troca, retorna YES
    assert exchange([2], [1]) == 'YES'


def test_c6_r1():
    # [R1/fronteira] lst1 com um único elemento ímpar e lst2 com um único elemento par: a troca é possível, retorna YES
    assert exchange([1], [2]) == 'YES'


def test_c7_r1():
    # [R1/fronteira] lst1 com um único elemento ímpar e lst2 com um único elemento ímpar: não há par disponível, retorna NO
    assert exchange([1], [3]) == 'NO'


def test_c8_r1():
    # [R1/normal] Há quantidade suficiente de pares em lst2 para trocar todos os ímpares de lst1 (2 ímpares, 2 pares), retorna YES
    assert exchange([1, 3, 4], [2, 6, 8]) == 'YES'


def test_c9_r1():
    # [R1/normal] Quantidade de pares em lst2 insuficiente para trocar todos os ímpares de lst1 (3 ímpares, 2 pares), retorna NO
    assert exchange([1, 3, 5], [2, 4]) == 'NO'


def test_c10_r1():
    # [R1/normal] Listas com números negativos: pares e ímpares são identificados corretamente, retorna YES
    assert exchange([-1, -2], [-4, 6]) == 'YES'


def test_c11_r1():
    # [R1/normal] Listas com zero: zero é par; lst1 de ímpares e lst2 contendo zero como único par, retorna YES
    assert exchange([1], [0]) == 'YES'


def test_c12_r1():
    # [R1/normal] lst1 já contém apenas pares e lst2 contém apenas ímpares, nenhuma troca é necessária, retorna YES
    assert exchange([2, 4, 6], [1, 3, 5]) == 'YES'
