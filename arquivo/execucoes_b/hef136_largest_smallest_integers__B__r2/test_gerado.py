"""Testes gerados pela condição B (agente) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista com positivos e sem negativos: a é None e b é o menor positivo (exemplo da docstring)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == [None, 1]


def test_c2_r1():
    # [R1/normal] Lista com negativos e positivos: a é o maior negativo e b é o menor positivo
    assert largest_smallest_integers([-3, -1, -7, 4, 2, 9]) == [-1, 2]


def test_c3_r1():
    # [R1/normal] Lista somente com negativos: b é None e a é o maior negativo
    assert largest_smallest_integers([-5, -2, -9]) == [-2, None]


def test_c4_r1():
    # [R1/fronteira] Lista vazia: ambos os valores são None
    assert largest_smallest_integers([]) == [None, None]


def test_c5_r1():
    # [R1/fronteira] Lista com apenas zero: zero não é positivo nem negativo, logo ambos são None (exemplo da docstring)
    assert largest_smallest_integers([0]) == [None, None]


def test_c6_r1():
    # [R1/fronteira] Zero misturado com negativos e positivos não entra em nenhum dos dois critérios
    assert largest_smallest_integers([0, -4, 0, 6, 0]) == [-4, 6]


def test_c7_r1():
    # [R1/fronteira] Lista somente com zeros: ambos None
    assert largest_smallest_integers([0, 0, 0]) == [None, None]


def test_c8_r1():
    # [R1/fronteira] Único elemento positivo: a é None e b é esse valor
    assert largest_smallest_integers([7]) == [None, 7]


def test_c9_r1():
    # [R1/fronteira] Único elemento negativo: a é esse valor e b é None
    assert largest_smallest_integers([-7]) == [-7, None]


def test_c10_r1():
    # [R1/fronteira] Negativo com maior valor absoluto não é necessariamente o maior negativo: deve retornar o negativo mais próximo de zero
    assert largest_smallest_integers([-100, -1, -50]) == [-1, None]


def test_c11_r1():
    # [R1/fronteira] Positivo de maior valor não é o menor: deve retornar o menor positivo
    assert largest_smallest_integers([100, 1, 50]) == [None, 1]


def test_c12_r1():
    # [R1/fronteira] Valores repetidos: o resultado é o mesmo valor
    assert largest_smallest_integers([-2, -2, 3, 3]) == [-2, 3]


def test_c13_r1():
    # [R1/fronteira] Valores muito grandes em módulo são tratados como quaisquer outros inteiros
    assert largest_smallest_integers([-10**30, 10**30, -1, 1]) == [-1, 1]
