"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e positivos; a é o maior negativo e b o menor positivo
    r = largest_smallest_integers([2, 4, 1, 3, 5, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c2_r1():
    # [R1/normal] Lista com negativos e positivos, ambos presentes
    r = largest_smallest_integers([-3, -1, -7, 4, 2, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 2)


def test_c3_r1():
    # [R1/normal] Somente negativos: b deve ser None
    r = largest_smallest_integers([-5, -2, -9])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, None)


def test_c4_r1():
    # [R1/normal] Somente positivos: a deve ser None
    r = largest_smallest_integers([5, 2, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 2)


def test_c5_r1():
    # [R1/normal] Lista vazia: (None, None)
    r = largest_smallest_integers([])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c6_r1():
    # [R1/fronteira] Apenas o zero: não é positivo nem negativo, retorna (None, None)
    r = largest_smallest_integers([0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c7_r1():
    # [R1/fronteira] Zero junto com negativos e positivos não deve ser escolhido como b
    r = largest_smallest_integers([0, -4, 3, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (-4, 3)


def test_c8_r1():
    # [R1/fronteira] Apenas zeros repetidos: (None, None)
    r = largest_smallest_integers([0, 0, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c9_r1():
    # [R1/fronteira] Menor positivo possível (1) com negativo -1
    r = largest_smallest_integers([-1, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 1)


def test_c10_r1():
    # [R1/fronteira] Único negativo -1 e único positivo 1 na ordem inversa
    r = largest_smallest_integers([1, -1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 1)


def test_c11_r1():
    # [R1/fronteira] Negativo -1 como único elemento: a=-1, b=None
    r = largest_smallest_integers([-1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c12_r1():
    # [R1/fronteira] Positivo 1 como único elemento: a=None, b=1
    r = largest_smallest_integers([1])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c13_r1():
    # [R1/fronteira] Negativos próximos de zero: o maior negativo (-1) deve ser escolhido
    r = largest_smallest_integers([-10, -1, -5])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c14_r1():
    # [R1/fronteira] Positivos próximos de zero: o menor positivo (1) deve ser escolhido
    r = largest_smallest_integers([10, 1, 5])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c15_r1():
    # [R1/normal] Valores repetidos entre os negativos e positivos
    r = largest_smallest_integers([-2, -2, 3, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 3)


def test_c16_r1():
    # [R1/normal] Lista com um único negativo e vários positivos
    r = largest_smallest_integers([8, -6, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (-6, 4)


def test_c17_r1():
    # [R1/normal] Lista com um único positivo e vários negativos
    r = largest_smallest_integers([-8, 6, -4])
    assert type(r).__name__ == 'tuple'
    assert r == (-4, 6)


def test_c18_r1():
    # [R1/normal] Negativos e positivos fora de ordem
    r = largest_smallest_integers([4, -2, 9, -8, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 1)


def test_c19_r1():
    # [R1/normal] Lista com apenas dois elementos, um negativo e um positivo
    r = largest_smallest_integers([-3, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, 7)


def test_c20_r1():
    # [R1/normal] Lista com valores grandes em magnitude
    r = largest_smallest_integers([-1000, 500, -20, 300])
    assert type(r).__name__ == 'tuple'
    assert r == (-20, 300)


def test_c21_r1():
    # [R1/normal] Lista com todos os elementos idênticos e positivos
    r = largest_smallest_integers([7, 7, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 7)


def test_c22_r1():
    # [R1/normal] Lista com todos os elementos idênticos e negativos
    r = largest_smallest_integers([-7, -7, -7])
    assert type(r).__name__ == 'tuple'
    assert r == (-7, None)


def test_c23_r1():
    # [R1/normal] Lista longa com negativos e positivos misturados
    r = largest_smallest_integers([5, -1, 9, -3, 2, -8, 6, 4, -2, 1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 1)
