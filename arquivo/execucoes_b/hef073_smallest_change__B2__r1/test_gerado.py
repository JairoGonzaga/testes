"""Testes gerados pela condição B2 (agente v2) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 elementos, 4 trocas necessárias para formar palíndromo
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 7 elementos, uma troca basta
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: array já é palíndromo, zero trocas
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio já é palíndromo
    assert smallest_change([]) == 0


def test_c5_r1():
    # [R1/fronteira] Um único elemento já é palíndromo
    assert smallest_change([7]) == 0


def test_c6_r1():
    # [R1/fronteira] Dois elementos iguais já são palíndromo
    assert smallest_change([5, 5]) == 0


def test_c7_r1():
    # [R1/fronteira] Dois elementos diferentes exigem uma única troca
    assert smallest_change([1, 2]) == 1


def test_c8_r1():
    # [R1/normal] Três elementos com extremos diferentes: uma troca no extremo basta
    assert smallest_change([1, 2, 3]) == 1


def test_c9_r1():
    # [R1/normal] Array par já palíndromo com elementos repetidos
    assert smallest_change([4, 9, 9, 4]) == 0


def test_c10_r1():
    # [R1/normal] Array par com um par de extremos diferente: uma troca
    assert smallest_change([1, 2, 3, 1]) == 1


def test_c11_r1():
    # [R1/normal] Todos os pares de extremos diferentes em array par de 4 elementos: duas trocas
    assert smallest_change([1, 2, 3, 4]) == 2


def test_c12_r1():
    # [R1/normal] Array de elementos iguais é palíndromo
    assert smallest_change([3, 3, 3, 3, 3]) == 0


def test_c13_r1():
    # [R1/normal] Array com valores negativos e zero, uma troca
    assert smallest_change([-1, 0, 5, -2, -1]) == 1


def test_c14_r1():
    # [R1/normal] Array com valores negativos palíndromo
    assert smallest_change([-3, 0, -3]) == 0


def test_c15_r1():
    # [R1/normal] Array longo com um único par de extremos divergente
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8, 9, 1]) == 1


def test_c16_r1():
    # [R1/normal] Array longo onde metade dos pares diverge: 3 pares diferentes, 3 trocas
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 1, 2, 3]) == 3


def test_c17_r1():
    # [R1/normal] Palíndromo grande com valores repetidos, zero trocas
    assert smallest_change([9, 8, 7, 6, 5, 4, 5, 6, 7, 8, 9]) == 0


def test_c18_r1():
    # [R1/normal] Array de tamanho 5 com extremos iguais e centro diferente: zero trocas
    assert smallest_change([2, 7, 1, 7, 2]) == 0


def test_c19_r1():
    # [R1/normal] Array de tamanho 5 com ambos os pares externos divergentes: duas trocas
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_c20_r1():
    # [R1/normal] Array com valores grandes, um par divergente
    assert smallest_change([1000000, 5, 1000001]) == 1
