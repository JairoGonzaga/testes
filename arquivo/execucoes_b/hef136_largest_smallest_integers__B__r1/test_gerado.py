"""Testes gerados pela condição B (agente) para hef136_largest_smallest_integers."""

import math

import pytest

from alvo import largest_smallest_integers


def test_c1_r1():
    # [R1/normal] Lista com positivos e sem negativos: a deve ser None e b o menor positivo
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == [None, 1]


def test_c2_r1():
    # [R1/normal] Lista com negativos e positivos: a é o maior negativo (mais próximo de zero) e b o menor positivo
    assert largest_smallest_integers([-3, -1, -7, 4, 2, 9]) == [-1, 2]


def test_c3_r1():
    # [R1/normal] Lista com apenas negativos: a é o maior negativo e b é None
    assert largest_smallest_integers([-5, -2, -9]) == [-2, None]


def test_c4_r1():
    # [R1/normal] Lista com apenas positivos e sem negativos: a é None e b é o menor positivo
    assert largest_smallest_integers([10, 3, 7]) == [None, 3]


def test_c5_r1():
    # [R1/fronteira] Lista vazia: nem negativos nem positivos, retorna (None, None)
    assert largest_smallest_integers([]) == [None, None]


def test_c6_r1():
    # [R1/fronteira] Apenas zero: zero não é positivo nem negativo, retorna (None, None)
    assert largest_smallest_integers([0]) == [None, None]


def test_c7_r1():
    # [R1/fronteira] Zero misturado com negativos e positivos é ignorado; a e b são determinados pelos demais valores
    assert largest_smallest_integers([0, -4, 0, 6]) == [-4, 6]


def test_c8_r1():
    # [R1/fronteira] Apenas zeros: nenhum negativo nem positivo, retorna (None, None)
    assert largest_smallest_integers([0, 0, 0]) == [None, None]


def test_c9_r1():
    # [R1/fronteira] Único negativo -1 (menor magnitude possível entre negativos inteiros): a é -1 e b é None
    assert largest_smallest_integers([-1]) == [-1, None]


def test_c10_r1():
    # [R1/fronteira] Único positivo 1 (menor positivo inteiro): a é None e b é 1
    assert largest_smallest_integers([1]) == [None, 1]


def test_c11_r1():
    # [R1/fronteira] Negativo e positivo de mesma magnitude: a é -1 e b é 1
    assert largest_smallest_integers([-1, 1]) == [-1, 1]


def test_c12_r1():
    # [R1/fronteira] Valores grandes: a é o maior negativo (mais próximo de zero) e b o menor positivo, mesmo com inteiros muito grandes
    assert largest_smallest_integers([-10**30, -10**20, 10**20, 10**30]) == [-10**20, 10**20]


def test_c13_r1():
    # [R1/normal] Repetição de valores: o maior negativo e o menor positivo são retornados corretamente quando há duplicados
    assert largest_smallest_integers([-2, -2, 5, 5, 3, 3]) == [-2, 3]
