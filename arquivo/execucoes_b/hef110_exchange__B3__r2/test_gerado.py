"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef110_exchange."""

import math

import pytest

from alvo import exchange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: listas já todas pares em lst1 com lst2 idêntica resulta em YES
    r = exchange([1, 2, 3, 4], [1, 2, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: lst2 sem pares suficientes para trocar pelos ímpares de lst1 resulta em NO
    r = exchange([1, 2, 3, 4], [1, 5, 3, 4])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c3_r1():
    # [R1/normal] lst1 com ímpares e lst2 com pares suficientes para substituí-los resulta em YES
    r = exchange([1, 3], [2, 4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c4_r1():
    # [R1/normal] lst1 com um único ímpar e lst2 com um par resulta em YES
    r = exchange([1], [2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c5_r1():
    # [R1/normal] lst1 com um único ímpar e lst2 apenas com ímpares resulta em NO
    r = exchange([1], [3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c6_r1():
    # [R1/normal] lst1 já toda par, lst2 toda ímpar: não há o que trocar, resulta em YES
    r = exchange([2, 4], [1, 3])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c7_r1():
    # [R1/normal] Quantidade de pares em lst2 menor que a de ímpares em lst1 resulta em NO
    r = exchange([1, 3, 5], [2, 4])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c8_r1():
    # [R1/normal] Quantidade de pares em lst2 igual à de ímpares em lst1 resulta em YES
    r = exchange([1, 3, 4], [2, 6])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c9_r1():
    # [R1/normal] Pares excedentes em lst2 não impedem a troca, resulta em YES
    r = exchange([1, 2], [4, 6, 8])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c10_r1():
    # [R1/normal] Listas com um único elemento cada, ambos pares, resulta em YES
    r = exchange([2], [4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c11_r1():
    # [R1/normal] Zero é par, lst1 com zero e ímpar, lst2 com par resulta em YES
    r = exchange([0, 1], [2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c12_r1():
    # [R1/normal] Números negativos pares e ímpares são classificados pela paridade, resulta em YES
    r = exchange([-1, -2], [4])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c13_r1():
    # [R1/normal] Número negativo ímpar em lst1 sem par suficiente em lst2 resulta em NO
    r = exchange([-3, 2], [1, 3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c14_r1():
    # [R1/fronteira] Limite: exatamente um ímpar a mais que pares disponíveis resulta em NO
    r = exchange([1, 3], [2])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c16_r1():
    # [R1/fronteira] Limite: lst1 com apenas um ímpar e nenhum par em lst2 resulta em NO
    r = exchange([7], [1])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c17_r1():
    # [R1/fronteira] Limite: lst1 com apenas um par e lst2 vazia-de-pares resulta em YES
    r = exchange([4], [5])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c18_r1():
    # [R1/fronteira] Limite: lst1 de tamanho um com ímpar e lst2 de tamanho um com par resulta em YES
    r = exchange([9], [8])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c19_r1():
    # [R1/fronteira] Limite: listas de tamanhos diferentes com pares suficientes em lst2 resulta em YES
    r = exchange([1, 3, 5], [2, 4, 6, 8])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c20_r1():
    # [R1/fronteira] Limite: lst1 com muitos ímpares e apenas um par em lst2 resulta em NO
    r = exchange([1, 3, 5, 7], [2])
    assert type(r).__name__ == 'str'
    assert r == 'NO'


def test_c21_r1():
    # [R1/normal] Grande quantidade de pares em lst2 compensa muitos ímpares em lst1, resulta em YES
    r = exchange([1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2])
    assert type(r).__name__ == 'str'
    assert r == 'YES'


def test_c22_r1():
    # [R1/normal] Mistura de ímpares e pares em lst2 sem pares suficientes resulta em NO
    r = exchange([1, 3, 5], [1, 2, 3])
    assert type(r).__name__ == 'str'
    assert r == 'NO'
