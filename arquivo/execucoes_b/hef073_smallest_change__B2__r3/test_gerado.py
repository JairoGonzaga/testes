"""Testes gerados pela condição B2 (agente v2) para hef073_smallest_change."""

import math

import pytest

from alvo import smallest_change


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 elementos com 4 trocas necessárias
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 1 troca necessária (7 elementos)
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: já é palíndromo, 0 trocas
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_c4_r1():
    # [R1/fronteira] Array vazio é palíndromo, 0 trocas
    assert smallest_change([]) == 0


def test_c5_r1():
    # [R1/fronteira] Array com um único elemento é palíndromo, 0 trocas
    assert smallest_change([7]) == 0


def test_c6_r1():
    # [R1/fronteira] Dois elementos iguais já formam palíndromo, 0 trocas
    assert smallest_change([5, 5]) == 0


def test_c7_r1():
    # [R1/fronteira] Dois elementos diferentes: 1 troca basta
    assert smallest_change([1, 2]) == 1


def test_c8_r1():
    # [R1/normal] Três elementos, extremos diferentes: 1 troca
    assert smallest_change([1, 2, 3]) == 1


def test_c9_r1():
    # [R1/normal] Três elementos, extremos iguais: 0 trocas
    assert smallest_change([4, 9, 4]) == 0


def test_c10_r1():
    # [R1/normal] Quatro elementos totalmente diferentes: 2 trocas
    assert smallest_change([1, 2, 3, 4]) == 2


def test_c11_r1():
    # [R1/normal] Todos os elementos iguais: 0 trocas
    assert smallest_change([3, 3, 3, 3, 3]) == 0


def test_c12_r1():
    # [R1/normal] Par de extremos diferente no meio de array já simétrico: 1 troca
    assert smallest_change([1, 2, 9, 2, 3]) == 1


def test_c13_r1():
    # [R1/normal] Array de tamanho par com um único par assimétrico: 1 troca
    assert smallest_change([1, 2, 2, 2]) == 1


def test_c14_r1():
    # [R1/normal] Array de tamanho par já palíndromo: 0 trocas
    assert smallest_change([1, 2, 2, 1]) == 0


def test_c15_r1():
    # [R1/normal] Valores negativos com um par divergente: 1 troca
    assert smallest_change([-1, 5, -2, -1]) == 1


def test_c16_r1():
    # [R1/normal] Valores negativos já palíndromos: 0 trocas
    assert smallest_change([-3, -7, -3]) == 0


def test_c17_r1():
    # [R1/normal] Zeros e uma divergência nas extremidades: 1 troca
    assert smallest_change([0, 0, 0, 1]) == 1


def test_c18_r1():
    # [R1/normal] Array longo com três pares divergentes: 3 trocas
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8]) == 4


def test_c19_r1():
    # [R1/normal] Array longo palíndromo com elemento central distinto: 0 trocas
    assert smallest_change([9, 8, 7, 6, 5, 6, 7, 8, 9]) == 0


def test_c20_r1():
    # [R1/normal] Pares divergentes mistos em array de tamanho ímpar: 2 trocas
    assert smallest_change([1, 2, 3, 4, 5, 6, 8]) == 2


def test_c21_r1():
    # [R1/fronteira] Pares com diferença apenas no mais interno: 1 troca
    assert smallest_change([1, 2, 3, 4, 4, 2, 2]) == 1


def test_c22_r1():
    # [R1/normal] Array com valores grandes e um par divergente: 1 troca
    assert smallest_change([1000000, 5, 1000001]) == 1
