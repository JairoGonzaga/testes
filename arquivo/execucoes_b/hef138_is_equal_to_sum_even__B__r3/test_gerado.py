"""Testes gerados pela condição B (agente) para hef138_is_equal_to_sum_even."""

import math

import pytest

from alvo import is_equal_to_sum_even


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 4 não pode ser soma de 4 pares positivos (menor soma possível é 8)
    assert is_equal_to_sum_even(4) == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 6 não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(6) == False


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2+2+2+2 é soma de 4 pares positivos
    assert is_equal_to_sum_even(8) == True


def test_c4_r1():
    # [R1/fronteira] Valor ímpar logo acima do mínimo: 9 não é soma de 4 pares (soma de pares é sempre par)
    assert is_equal_to_sum_even(9) == False


def test_c5_r1():
    # [R1/fronteira] Par logo acima do mínimo: 10 = 2+2+2+4 é soma de 4 pares positivos
    assert is_equal_to_sum_even(10) == True


def test_c6_r1():
    # [R1/normal] Par grande: 16 = 4+4+4+4 é soma de 4 pares positivos
    assert is_equal_to_sum_even(16) == True


def test_c7_r1():
    # [R1/fronteira] Zero não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(0) == False


def test_c8_r1():
    # [R1/fronteira] Negativo par não pode ser soma de pares positivos
    assert is_equal_to_sum_even(-8) == False


def test_c9_r1():
    # [R1/normal] Par de valor 2 (abaixo do mínimo 8) não é soma de 4 pares positivos
    assert is_equal_to_sum_even(2) == False


def test_c10_r1():
    # [R1/normal] Par grande não divisível pela estrutura: 18 = 2+2+2+12 é soma válida
    assert is_equal_to_sum_even(18) == True
