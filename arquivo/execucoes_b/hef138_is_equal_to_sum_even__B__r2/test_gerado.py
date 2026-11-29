"""Testes gerados pela condição B (agente) para hef138_is_equal_to_sum_even."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 4 não pode ser soma de 4 pares positivos (menor soma possível é 2+2+2+2=8)
    assert is_equal_to_sum_even(4) == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 6 não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(6) == False


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2+2+2+2 é soma de 4 pares positivos
    assert is_equal_to_sum_even(8) == True


def test_c4_r1():
    # [R1/fronteira] Valor logo abaixo da menor soma válida (7 é ímpar, não pode ser soma de pares)
    assert is_equal_to_sum_even(7) == False


def test_c5_r1():
    # [R1/fronteira] Valor logo acima da menor soma válida: 10 = 2+2+2+4
    assert is_equal_to_sum_even(10) == True


def test_c6_r1():
    # [R1/normal] Número par maior que 8: 12 = 2+2+4+4
    assert is_equal_to_sum_even(12) == True


def test_c7_r1():
    # [R1/normal] Número ímpar grande não pode ser soma de pares
    assert is_equal_to_sum_even(25) == False


def test_c8_r1():
    # [R1/normal] Zero não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(0) == False


def test_c9_r1():
    # [R1/normal] Número negativo não pode ser soma de pares positivos
    assert is_equal_to_sum_even(-8) == False
