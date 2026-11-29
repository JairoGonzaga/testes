"""Testes gerados pela condição B (agente) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista com positivos e sem negativos: a deve ser None e b o menor positivo
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_c2_r1():
    # [R1/normal] Lista com negativos e positivos: a é o maior negativo (mais próximo de zero) e b o menor positivo
    assert largest_smallest_integers([-5, -2, -9, 3, 1, 7]) == (-2, 1)


def test_c3_r1():
    # [R1/normal] Lista apenas com negativos: b deve ser None
    assert largest_smallest_integers([-3, -1, -7]) == (-1, None)


def test_c4_r1():
    # [R1/normal] Lista vazia: ambos None
    assert largest_smallest_integers([]) == (None, None)


def test_c5_r1():
    # [R1/fronteira] Lista contendo apenas zero: não há negativos nem positivos, ambos None
    assert largest_smallest_integers([0]) == (None, None)


def test_c6_r1():
    # [R1/fronteira] Zero não conta como positivo nem negativo: com zero e apenas positivos, a é None e b é o menor positivo
    assert largest_smallest_integers([0, 4, 2]) == (None, 2)


def test_c7_r1():
    # [R1/fronteira] Zero não conta como negativo: com zero e apenas negativos, b é None e a é o maior negativo
    assert largest_smallest_integers([0, -4, -2]) == (-2, None)


def test_c8_r1():
    # [R1/fronteira] Lista apenas com o inteiro positivo 1 (menor positivo possível): a None, b 1
    assert largest_smallest_integers([1]) == (None, 1)


def test_c9_r1():
    # [R1/fronteira] Lista apenas com o inteiro negativo -1 (maior negativo possível): a -1, b None
    assert largest_smallest_integers([-1]) == (-1, None)


def test_c10_r1():
    # [R1/normal] Valor positivo repetido: b é o menor positivo, não afetado por repetições
    assert largest_smallest_integers([5, 5, 5]) == (None, 5)


def test_c11_r1():
    # [R1/normal] Negativo repetido: a é o maior negativo, não afetado por repetições
    assert largest_smallest_integers([-4, -4, -4]) == (-4, None)


def test_c12_r1():
    # [R1/fronteira] Inteiros grandes de ambos os sinais: a é o negativo de maior valor e b o positivo de menor valor
    assert largest_smallest_integers([10**30, -10**30, -10**20, 10**20]) == (-10**20, 10**20)
