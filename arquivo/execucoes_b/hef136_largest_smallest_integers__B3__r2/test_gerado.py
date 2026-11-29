"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista com negativos e positivos; maior negativo e menor positivo
    r = largest_smallest_integers([2, -4, 1, -3, 5, -7])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: apenas positivos, a deve ser None
    r = largest_smallest_integers([2, 4, 1, 3, 5, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c3_r1():
    # [R1/normal] Apenas negativos, b deve ser None
    r = largest_smallest_integers([-2, -4, -1, -3])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c4_r1():
    # [R1/fronteira] Lista vazia: ambos None
    r = largest_smallest_integers([])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c5_r1():
    # [R1/fronteira] Apenas zero: ambos None (zero não é positivo nem negativo)
    r = largest_smallest_integers([0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c6_r1():
    # [R1/fronteira] Zero junto de positivos e negativos não deve ser escolhido como menor positivo
    r = largest_smallest_integers([0, -5, 3, 0, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (-5, 3)


def test_c7_r1():
    # [R1/fronteira] Um único negativo: a é esse valor, b None
    r = largest_smallest_integers([-1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c8_r1():
    # [R1/fronteira] Um único positivo: b é esse valor, a None
    r = largest_smallest_integers([1])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c9_r1():
    # [R1/fronteira] Menor positivo é 1 (limite inferior de positivo inteiro)
    r = largest_smallest_integers([5, 1, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 1)


def test_c10_r1():
    # [R1/fronteira] Maior negativo é -1 (limite superior de negativo inteiro)
    r = largest_smallest_integers([-9, -1, -5])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, None)


def test_c11_r1():
    # [R1/normal] Negativo mais próximo de zero deve ser escolhido como 'largest' (ex.: -1 > -5)
    r = largest_smallest_integers([-5, -2, -8])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, None)


def test_c12_r1():
    # [R1/normal] Positivo mínimo não está no início nem no fim da lista
    r = largest_smallest_integers([10, 4, 7, 2, 9])
    assert type(r).__name__ == 'tuple'
    assert r == (None, 2)


def test_c13_r1():
    # [R1/normal] Valores repetidos de negativos e positivos
    r = largest_smallest_integers([-3, 2, -3, 2, 2])
    assert type(r).__name__ == 'tuple'
    assert r == (-3, 2)


def test_c14_r1():
    # [R1/normal] Lista ordenada crescente com negativos e positivos
    r = largest_smallest_integers([-6, -2, 1, 4])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 1)


def test_c15_r1():
    # [R1/normal] Lista ordenada decrescente com negativos e positivos
    r = largest_smallest_integers([4, 1, -2, -6])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 1)


def test_c16_r1():
    # [R1/normal] Lista com um único elemento negativo grande em módulo
    r = largest_smallest_integers([-100])
    assert type(r).__name__ == 'tuple'
    assert r == (-100, None)


def test_c17_r1():
    # [R1/normal] Lista com apenas zeros repetidos: ambos None
    r = largest_smallest_integers([0, 0, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (None, None)


def test_c18_r1():
    # [R1/normal] Positivo grande e negativo pequeno em módulo
    r = largest_smallest_integers([50, -2])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, 50)


def test_c19_r1():
    # [R1/fronteira] Par de valores opostos: -1 e 1 são escolhidos corretamente
    r = largest_smallest_integers([1, -1])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 1)


def test_c20_r1():
    # [R1/normal] Lista longa com muitos valores e um único negativo e positivo relevantes
    r = largest_smallest_integers([3, 8, 0, 6, -4, 9, 2, 7])
    assert type(r).__name__ == 'tuple'
    assert r == (-4, 2)


def test_c21_r1():
    # [R1/invalida] Lista contendo somente zero e um negativo; b deve ser None
    r = largest_smallest_integers([0, -2, 0])
    assert type(r).__name__ == 'tuple'
    assert r == (-2, None)


def test_c22_r1():
    # [R1/normal] Lista com negativos e positivos fora de ordem, sem zero
    r = largest_smallest_integers([-1, 7, -9, 3, 12])
    assert type(r).__name__ == 'tuple'
    assert r == (-1, 3)
