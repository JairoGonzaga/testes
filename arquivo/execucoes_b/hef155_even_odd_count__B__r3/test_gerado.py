"""Testes gerados pela condição B (agente) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem 1 dígito par (2) e 1 dígito ímpar (1), o sinal é ignorado
    assert even_odd_count(-12) == [1, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com número positivo: 123 tem 1 dígito par (2) e 2 dígitos ímpares (1 e 3)
    assert even_odd_count(123) == [1, 2]


def test_c3_r1():
    # [R1/normal] Número com apenas dígitos pares: 246 tem 3 pares e 0 ímpares
    assert even_odd_count(246) == [3, 0]


def test_c4_r1():
    # [R1/normal] Número com apenas dígitos ímpares: 135 tem 0 pares e 3 ímpares
    assert even_odd_count(135) == [0, 3]


def test_c5_r1():
    # [R1/fronteira] Zero: o dígito 0 é par, logo o resultado é (1, 0)
    assert even_odd_count(0) == [1, 0]


def test_c6_r1():
    # [R1/fronteira] Um dígito ímpar isolado: 7 resulta em (0, 1)
    assert even_odd_count(7) == [0, 1]


def test_c7_r1():
    # [R1/fronteira] Um dígito par isolado: 8 resulta em (1, 0)
    assert even_odd_count(8) == [1, 0]


def test_c8_r1():
    # [R1/fronteira] Negativo de um dígito: -5 resulta em (0, 1), confirmando que o sinal não altera a contagem
    assert even_odd_count(-5) == [0, 1]


def test_c9_r1():
    # [R1/normal] Zeros internos e finais contam como dígitos pares: 1000 tem 3 pares (0,0,0) e 1 ímpar (1)
    assert even_odd_count(1000) == [3, 1]


def test_c10_r1():
    # [R1/normal] Número grande com muitos dígitos: 1234567890 tem 5 pares (2,4,6,8,0) e 5 ímpares (1,3,5,7,9)
    assert even_odd_count(1234567890) == [5, 5]


def test_c11_r1():
    # [R1/normal] Negativo com dígitos repetidos: -2222 tem 4 pares e 0 ímpares
    assert even_odd_count(-2222) == [4, 0]
