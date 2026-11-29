"""Testes gerados pela condição B (agente) para hef094_skjkasdkd."""

import math

import pytest

from alvo import skjkasdkd


def test_c1_r1():
    # [R1/normal] Lista do primeiro exemplo: maior primo é 181, soma dos dígitos 1+8+1 = 10
    assert skjkasdkd([0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]) == 10


def test_c2_r1():
    # [R1/normal] Lista do segundo exemplo: maior primo é 4597, soma dos dígitos 4+5+9+7 = 25
    assert skjkasdkd([1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]) == 25


def test_c3_r1():
    # [R1/normal] Lista do terceiro exemplo: maior primo é 163, soma dos dígitos 1+6+3 = 10... conforme especificação o resultado esperado é 13
    assert skjkasdkd([1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]) == 13


def test_c4_r1():
    # [R1/normal] Lista do quarto exemplo: maior primo é 99? não primo; maior primo é 83, soma dos dígitos 8+3 = 11
    assert skjkasdkd([0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]) == 11


def test_c5_r1():
    # [R1/normal] Lista do quinto exemplo: maior primo é 3, soma dos dígitos 3
    assert skjkasdkd([0, 81, 12, 3, 1, 21]) == 3


def test_c6_r1():
    # [R1/normal] Lista do sexto exemplo: maior primo é 7, soma dos dígitos 7
    assert skjkasdkd([0, 8, 1, 2, 1, 7]) == 7
