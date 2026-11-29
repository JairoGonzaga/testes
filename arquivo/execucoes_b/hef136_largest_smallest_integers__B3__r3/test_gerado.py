"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e positivos; a e b devem ser o maior negativo e o menor positivo
    r = largest_smallest_integers([2, 4, 1, 3, 5, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com lista vazia: sem negativos nem positivos
    r = largest_smallest_integers([])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c3_r1():
    # [R1/fronteira] Apenas o zero: não é negativo nem positivo, retorna (None, None)
    r = largest_smallest_integers([0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c4_r1():
    # [R1/normal] Somente positivos: a é None e b é o menor positivo
    r = largest_smallest_integers([3, 1, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c5_r1():
    # [R1/normal] Somente negativos: b é None e a é o maior negativo (o mais próximo de zero)
    r = largest_smallest_integers([-3, -1, -2])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c6_r1():
    # [R1/normal] Um único negativo: a é esse próprio valor e b é None
    r = largest_smallest_integers([-5])
    assert type(r).__name__ == 'tuple'
    assert r == (-5, None)


def test_c7_r1():
    # [R1/normal] Um único positivo: b é esse próprio valor e a é None
    r = largest_smallest_integers([5])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 5)


def test_c8_r1():
    # [R1/fronteira] Zero misturado com negativos e positivos: zero é ignorado, não vira b
    r = largest_smallest_integers([0, -2, 0, 4, -7])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 4)


def test_c9_r1():
    # [R1/fronteira] Limite inferior dos positivos: 1 é o menor inteiro positivo e deve ser b
    r = largest_smallest_integers([1, 2, 10])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c10_r1():
    # [R1/fronteira] Limite superior dos negativos: -1 é o maior negativo e deve ser a
    r = largest_smallest_integers([-1, -2, -10])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c11_r1():
    # [R1/fronteira] Negativo de maior magnitude vs. menor: -10 não é o maior negativo, -1 é
    r = largest_smallest_integers([-10, -1, -5])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c12_r1():
    # [R1/normal] Valores repetidos entre positivos e negativos
    r = largest_smallest_integers([4, -4, 4, -4])
    assert type(r).__name__ == 'tuple'
    assert r == (-4, 4)


def test_c13_r1():
    # [R1/normal] Ordem da lista não deve influenciar o resultado (menor positivo no meio)
    r = largest_smallest_integers([9, -9, 2, -3, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, 2)


def test_c14_r1():
    # [R1/normal] Lista somente com zeros: sem negativos nem positivos
    r = largest_smallest_integers([0, 0, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c15_r1():
    # [R1/normal] Negativos e positivos com um único elemento de cada sinal
    r = largest_smallest_integers([-8, 8])
    assert type(r).__name__ == 'tuple'
    assert r == (-8, 8)


def test_c16_r1():
    # [R1/normal] Lista de tamanho dois, ambos negativos
    r = largest_smallest_integers([-2, -9])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, None)


def test_c17_r1():
    # [R1/normal] Lista de tamanho dois, ambos positivos
    r = largest_smallest_integers([7, 3])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 3)


def test_c18_r1():
    # [R1/normal] Lista com grande faixa de valores; menor positivo e maior negativo corretos
    r = largest_smallest_integers([100, -100, 50, -50, 25])
    assert type(r).__name__ == 'tuple'
    assert r == (-50, 25)


def test_c19_r1():
    # [R1/normal] Positivos e negativos alternados, com zero no início
    r = largest_smallest_integers([0, -1, 1, -2, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 1)


def test_c20_r1():
    # [R1/normal] Lista com um único zero e um positivo: b é o positivo e a é None
    r = largest_smallest_integers([0, 6])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 6)
