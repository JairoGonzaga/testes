"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com 8 elementos distintos (4 trocas esperadas)
    r = smallest_change([1, 2, 3, 5, 4, 7, 9, 6])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma única troca necessária para tornar palindromo
    r = smallest_change([1, 2, 3, 4, 3, 2, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: já é palindromo, nenhuma troca
    r = smallest_change([1, 2, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/fronteira] Lista vazia é trivialmente palindromo
    r = smallest_change([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento é palindromo
    r = smallest_change([7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos iguais já é palindromo
    r = smallest_change([4, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos diferentes: uma troca basta
    r = smallest_change([4, 9])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/normal] Lista de três elementos, extremos diferentes: uma troca
    r = smallest_change([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] Lista de três elementos, extremos iguais: zero trocas
    r = smallest_change([5, 9, 5])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Lista de tamanho par já palindromo
    r = smallest_change([1, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Lista de tamanho par com um par de extremos divergentes
    r = smallest_change([1, 2, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/normal] Todos os elementos iguais: zero trocas
    r = smallest_change([3, 3, 3, 3, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Elementos negativos com pares divergentes
    r = smallest_change([-1, 5, -2, -1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/normal] Elementos negativos já palindromo
    r = smallest_change([-3, 0, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Duas trocas: dois pares de extremos divergentes
    r = smallest_change([1, 2, 3, 4, 5, 6])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] Par de extremos com um elemento central repetido e assimetria em uma posição
    r = smallest_change([9, 1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Lista de zeros com um único elemento diferente no fim
    r = smallest_change([0, 0, 0, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/normal] Entrada com inteiros grandes, uma troca necessária
    r = smallest_change([1000000, 5, 999999])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Lista de tamanho 5 com três pares divergentes
    r = smallest_change([1, 2, 3, 4, 8])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Lista de tamanho 6 com um único par divergente no meio
    r = smallest_change([1, 2, 5, 6, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/fronteira] Lista de tamanho 2 com elementos negativos distintos
    r = smallest_change([-1, -2])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/normal] Lista longa de tamanho 10 já palindromo
    r = smallest_change([1, 2, 3, 4, 5, 5, 4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 0
