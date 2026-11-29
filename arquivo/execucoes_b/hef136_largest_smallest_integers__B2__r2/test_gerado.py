"""Testes gerados pela condição B2 (agente v2) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista: sem negativos, menor positivo é 1
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_c2_r1():
    # [R1/normal] Lista vazia: não há negativos nem positivos
    assert largest_smallest_integers([]) == (None, None)


def test_c3_r1():
    # [R1/fronteira] Lista somente com zero: zero não é positivo nem negativo
    assert largest_smallest_integers([0]) == (None, None)


def test_c4_r1():
    # [R1/normal] Somente negativos: a é o maior dos negativos (o mais próximo de zero)
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_c5_r1():
    # [R1/normal] Somente positivos: b é o menor dos positivos
    assert largest_smallest_integers([5, 3, 8]) == (None, 3)


def test_c6_r1():
    # [R1/normal] Mistura de negativos e positivos: a e b corretos
    assert largest_smallest_integers([-3, 4, -1, 7, -8, 2]) == (-1, 2)


def test_c7_r1():
    # [R1/fronteira] Zero ao lado de negativos e positivos: zero é ignorado
    assert largest_smallest_integers([0, -4, 0, 6, 0]) == (-4, 6)


def test_c8_r1():
    # [R1/fronteira] Zero com somente negativos: b deve ser None
    assert largest_smallest_integers([-1, 0, -3]) == (-1, None)


def test_c9_r1():
    # [R1/fronteira] Zero com somente positivos: a deve ser None
    assert largest_smallest_integers([0, 2, 9]) == (None, 2)


def test_c10_r1():
    # [R1/fronteira] Único negativo -1 (menor magnitude negativa possível inteira)
    assert largest_smallest_integers([-1]) == (-1, None)


def test_c11_r1():
    # [R1/fronteira] Único positivo 1 (menor inteiro positivo)
    assert largest_smallest_integers([1]) == (None, 1)


def test_c12_r1():
    # [R1/fronteira] Negativo de maior magnitude não deve ser escolhido como a; a é o mais próximo de zero
    assert largest_smallest_integers([-100, -1, -50]) == (-1, None)


def test_c13_r1():
    # [R1/normal] Positivo de maior valor não deve ser escolhido como b; b é o menor positivo
    assert largest_smallest_integers([100, 50, 7]) == (None, 7)


def test_c14_r1():
    # [R1/normal] Valores repetidos: a e b continuam corretos
    assert largest_smallest_integers([-2, -2, 3, 3, 1, 1]) == (-2, 1)


def test_c15_r1():
    # [R1/normal] Ordem da lista não altera o resultado (negativo maior aparece por último)
    assert largest_smallest_integers([-7, 9, -1]) == (-1, 9)


def test_c16_r1():
    # [R1/normal] Lista com um único elemento negativo grande
    assert largest_smallest_integers([-1000000]) == (-1000000, None)


def test_c17_r1():
    # [R1/normal] Lista com um único elemento positivo grande
    assert largest_smallest_integers([1000000]) == (None, 1000000)


def test_c18_r1():
    # [R1/normal] Inteiros muito grandes em módulo: a e b corretos
    assert largest_smallest_integers([-10**30, 10**30, -10**29, 10**29]) == (-10**29, 10**29)


def test_c19_r1():
    # [R1/normal] Lista com zeros e negativo único: b None
    assert largest_smallest_integers([0, 0, 0, -2]) == (-2, None)


def test_c20_r1():
    # [R1/normal] Lista com muitos valores mistos e ordem arbitrária
    assert largest_smallest_integers([12, -15, 0, 3, -2, 8, -9, 1, 0, -1]) == (-1, 1)


def test_c21_r1():
    # [R1/normal] Negativos e positivos alternados em ordem decrescente
    assert largest_smallest_integers([9, -8, 7, -6, 5, -4, 3, -2, 1]) == (-2, 1)
