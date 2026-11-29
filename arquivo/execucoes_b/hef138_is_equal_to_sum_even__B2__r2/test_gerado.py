"""Testes gerados pela condição B2 (agente v2) para hef138_is_equal_to_sum_even."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_c1_r1():
    # [R1/normal] n=4 não pode ser soma de exatamente 4 pares positivos (mínimo é 8)
    assert is_equal_to_sum_even(4) == False


def test_c2_r1():
    # [R1/normal] n=6 não pode ser soma de exatamente 4 pares positivos (mínimo é 8)
    assert is_equal_to_sum_even(6) == False


def test_c3_r1():
    # [R1/normal] n=8 = 2+2+2+2 é soma de 4 pares positivos
    assert is_equal_to_sum_even(8) == True


def test_c4_r1():
    # [R1/fronteira] n=0, abaixo do mínimo, não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(0) == False


def test_c5_r1():
    # [R1/fronteira] n=1 (ímpar, abaixo do mínimo) não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(1) == False


def test_c6_r1():
    # [R1/fronteira] n=7 (ímpar, logo a soma de pares não pode ser ímpar) retorna False
    assert is_equal_to_sum_even(7) == False


def test_c7_r1():
    # [R1/fronteira] n=9 (ímpar) retorna False
    assert is_equal_to_sum_even(9) == False


def test_c8_r1():
    # [R1/fronteira] n=10 = 2+2+2+4 é soma de 4 pares positivos
    assert is_equal_to_sum_even(10) == True


def test_c9_r1():
    # [R1/fronteira] n=12 = 2+2+2+6 é soma de 4 pares positivos
    assert is_equal_to_sum_even(12) == True


def test_c10_r1():
    # [R1/normal] n=14 = 2+2+4+6 é soma de 4 pares positivos
    assert is_equal_to_sum_even(14) == True


def test_c11_r1():
    # [R1/normal] n=16 = 4+4+4+4 é soma de 4 pares positivos
    assert is_equal_to_sum_even(16) == True


def test_c12_r1():
    # [R1/normal] n=20 é soma de 4 pares positivos
    assert is_equal_to_sum_even(20) == True


def test_c13_r1():
    # [R1/normal] n=100 é soma de 4 pares positivos
    assert is_equal_to_sum_even(100) == True


def test_c14_r1():
    # [R1/normal] n=1000 é par e grande, soma de 4 pares positivos
    assert is_equal_to_sum_even(1000) == True


def test_c15_r1():
    # [R1/normal] n=999 (ímpar grande) retorna False
    assert is_equal_to_sum_even(999) == False


def test_c16_r1():
    # [R1/normal] n=2 (par, abaixo do mínimo 8) retorna False
    assert is_equal_to_sum_even(2) == False


def test_c17_r1():
    # [R1/normal] n=18 = 2+4+6+6 é soma de 4 pares positivos
    assert is_equal_to_sum_even(18) == True


def test_c18_r1():
    # [R1/normal] n=-8 é negativo, não pode ser soma de pares positivos
    assert is_equal_to_sum_even(-8) == False


def test_c19_r1():
    # [R1/normal] n=-2 é negativo, retorna False
    assert is_equal_to_sum_even(-2) == False


def test_c20_r1():
    # [R1/normal] n=22 é par, soma de 4 pares positivos
    assert is_equal_to_sum_even(22) == True


def test_c21_r1():
    # [R1/normal] n=10**30 (par, muito grande) é soma de 4 pares positivos
    assert is_equal_to_sum_even(10**30) == True
