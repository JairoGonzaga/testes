"""Testes gerados pela condição B2 (agente v2) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista mista: maior negativo ausente, menor positivo é 1 (exemplo da docstring)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_c2_r1():
    # [R1/normal] Lista vazia: sem negativos nem positivos, retorna (None, None)
    assert largest_smallest_integers([]) == (None, None)


def test_c3_r1():
    # [R1/normal] Lista contendo apenas zero: não é positivo nem negativo, retorna (None, None)
    assert largest_smallest_integers([0]) == (None, None)


def test_c4_r1():
    # [R1/normal] Maior dos negativos (o mais próximo de zero) e menor dos positivos com negativos e positivos presentes
    assert largest_smallest_integers([-5, -2, -9, 3, 7, 1]) == (-2, 1)


def test_c5_r1():
    # [R1/normal] Somente negativos: 'b' deve ser None, 'a' é o maior negativo
    assert largest_smallest_integers([-3, -10, -1, -7]) == (-1, None)


def test_c6_r1():
    # [R1/normal] Somente positivos: 'a' deve ser None, 'b' é o menor positivo
    assert largest_smallest_integers([8, 3, 12, 5]) == (None, 3)


def test_c7_r1():
    # [R1/normal] Um único negativo: ele é o maior negativo
    assert largest_smallest_integers([-4]) == (-4, None)


def test_c8_r1():
    # [R1/normal] Um único positivo: ele é o menor positivo
    assert largest_smallest_integers([6]) == (None, 6)


def test_c9_r1():
    # [R1/normal] Negativos e positivos misturados com zero: zero é ignorado
    assert largest_smallest_integers([0, -2, 0, 5, 0, -8, 2]) == (-2, 2)


def test_c10_r1():
    # [R1/fronteira] Zero isolado entre negativos e positivos não é selecionado como nenhum dos dois
    assert largest_smallest_integers([-1, 0, 1]) == (-1, 1)


def test_c11_r1():
    # [R1/fronteira] Fronteira inferior de negativos: -1 é negativo e deve ser escolhido como maior negativo quando único
    assert largest_smallest_integers([-1]) == (-1, None)


def test_c12_r1():
    # [R1/fronteira] Fronteira inferior de positivos: 1 é positivo e menor positivo
    assert largest_smallest_integers([1]) == (None, 1)


def test_c13_r1():
    # [R1/fronteira] Zero com somente zeros repetidos: ambos None
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_c14_r1():
    # [R1/normal] Maior negativo deve ser o mais próximo de zero, não o de maior módulo
    assert largest_smallest_integers([-100, -1, -50]) == (-1, None)


def test_c15_r1():
    # [R1/normal] Menor positivo deve ser o menor valor, independentemente da ordem da lista
    assert largest_smallest_integers([90, 40, 7, 300, 2]) == (None, 2)


def test_c16_r1():
    # [R1/normal] Valores repetidos não alteram a escolha de maior negativo e menor positivo
    assert largest_smallest_integers([-3, -3, 4, 4, -3, 4]) == (-3, 4)


def test_c17_r1():
    # [R1/normal] Lista com grandes valores inteiros: seleção correta com inteiros de magnitude alta
    assert largest_smallest_integers([-10**30, 10**30, -5, 10**29]) == (-5, 10**29)


def test_c18_r1():
    # [R1/normal] Lista com negativo e positivo em ordem invertida no começo e fim
    assert largest_smallest_integers([9, -9, 8, -8]) == (-8, 8)


def test_c19_r1():
    # [R1/normal] Lista com apenas zeros e um positivo grande: 'a' None e 'b' é o positivo
    assert largest_smallest_integers([0, 0, 42, 0]) == (None, 42)


def test_c20_r1():
    # [R1/normal] Retorno é uma tupla (a, b) no formato definido pela regra
    assert largest_smallest_integers([-2, 6]) == (-2, 6)
