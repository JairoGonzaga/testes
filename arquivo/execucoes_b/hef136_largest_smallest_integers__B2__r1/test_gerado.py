"""Testes gerados pela condição B2 (agente v2) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista: maior negativo ausente, menor positivo é 1 (exemplo da docstring)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_c2_r1():
    # [R1/normal] Lista vazia: sem negativos nem positivos, retorna (None, None) (exemplo da docstring)
    assert largest_smallest_integers([]) == (None, None)


def test_c3_r1():
    # [R1/normal] Apenas zero: zero não é positivo nem negativo (exemplo da docstring)
    assert largest_smallest_integers([0]) == (None, None)


def test_c4_r1():
    # [R1/normal] Lista com negativos e positivos: retorna o maior negativo e o menor positivo
    assert largest_smallest_integers([-5, -2, -9, 3, 7, 1]) == (-2, 1)


def test_c5_r1():
    # [R1/normal] Somente negativos: o menor positivo deve ser None
    assert largest_smallest_integers([-3, -1, -7]) == (-1, None)


def test_c6_r1():
    # [R1/normal] Somente positivos: o maior negativo deve ser None
    assert largest_smallest_integers([4, 9, 2]) == (None, 2)


def test_c7_r1():
    # [R1/normal] Um único negativo: ele é o maior negativo
    assert largest_smallest_integers([-4]) == (-4, None)


def test_c8_r1():
    # [R1/normal] Um único positivo: ele é o menor positivo
    assert largest_smallest_integers([6]) == (None, 6)


def test_c9_r1():
    # [R1/normal] Zero misturado com negativos e positivos: zero é ignorado
    assert largest_smallest_integers([0, -3, 0, 5, 0]) == (-3, 5)


def test_c10_r1():
    # [R1/normal] Lista desordenada: o maior negativo é -1 e o menor positivo é 2
    assert largest_smallest_integers([10, -10, 2, -1, 8]) == (-1, 2)


def test_c11_r1():
    # [R1/normal] Valores repetidos: o resultado não é afetado pela duplicação
    assert largest_smallest_integers([-2, -2, 3, 3, 3]) == (-2, 3)


def test_c12_r1():
    # [R1/normal] Negativos muito grandes em módulo: maior negativo é o mais próximo de zero
    assert largest_smallest_integers([-1000, -999, -1001]) == (-999, None)


def test_c13_r1():
    # [R1/normal] Positivos grandes: menor positivo é o de menor valor absoluto entre eles
    assert largest_smallest_integers([500, 250, 1000]) == (None, 250)


def test_c14_r1():
    # [R1/fronteira] Fronteira: -1 é o menor negativo em módulo e deve ser escolhido como maior negativo
    assert largest_smallest_integers([-1, -2, 1, 2]) == (-1, 1)


def test_c15_r1():
    # [R1/fronteira] Fronteira: 1 é o menor inteiro positivo e deve ser escolhido como menor positivo
    assert largest_smallest_integers([1, 2, 3, -1]) == (-1, 1)


def test_c16_r1():
    # [R1/fronteira] Fronteira: zero sozinho entre apenas negativos não deve ser considerado positivo
    assert largest_smallest_integers([0, -5]) == (-5, None)


def test_c17_r1():
    # [R1/fronteira] Fronteira: zero sozinho entre apenas positivos não deve ser considerado negativo
    assert largest_smallest_integers([0, 5]) == (None, 5)


def test_c18_r1():
    # [R1/fronteira] Fronteira: lista com um único zero retorna (None, None)
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_c19_r1():
    # [R1/fronteira] Fronteira: valores grandes de magnitude elevada são tratados corretamente
    assert largest_smallest_integers([-10**30, 10**30]) == (-10**30, 10**30)


def test_c20_r1():
    # [R1/invalida] Entrada não-lista (inteiro) não atende ao contrato de uma lista de inteiros
    with pytest.raises(TypeError):
        largest_smallest_integers(5)


def test_c21_r1():
    # [R1/invalida] Argumento None no lugar da lista não é uma lista de inteiros
    with pytest.raises(TypeError):
        largest_smallest_integers(None)
