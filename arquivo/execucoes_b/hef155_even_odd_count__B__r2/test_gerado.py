"""Testes gerados pela condição B (agente) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem 1 dígito par (2) e 1 ímpar (1)
    assert even_odd_count(-12) == [1, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem 1 dígito par (2) e 2 ímpares (1 e 3)
    assert even_odd_count(123) == [1, 2]


def test_c3_r1():
    # [R1/fronteira] Zero é um único dígito par, portanto resultado (1, 0)
    assert even_odd_count(0) == [1, 0]


def test_c4_r1():
    # [R1/fronteira] Um dígito ímpar isolado retorna (0, 1)
    assert even_odd_count(7) == [0, 1]


def test_c5_r1():
    # [R1/fronteira] Um dígito par isolado positivo retorna (1, 0)
    assert even_odd_count(8) == [1, 0]


def test_c6_r1():
    # [R1/normal] Número composto apenas por dígitos pares: 2468 tem 4 pares e 0 ímpares
    assert even_odd_count(2468) == [4, 0]


def test_c7_r1():
    # [R1/normal] Número composto apenas por dígitos ímpares: 13579 tem 0 pares e 5 ímpares
    assert even_odd_count(13579) == [0, 5]


def test_c8_r1():
    # [R1/normal] Sinal negativo não altera a contagem: -123 deve dar o mesmo resultado de 123, (1, 2)
    assert even_odd_count(-123) == [1, 2]


def test_c9_r1():
    # [R1/fronteira] Zero à esquerda não existe em inteiros; o zero de -10 conta como par e 1 como ímpar, resultado (1, 1)
    assert even_odd_count(-10) == [1, 1]


def test_c10_r1():
    # [R1/normal] Número grande com muitos dígitos: 10**30 tem dígito 1 seguido de 30 zeros, logo 30 pares e 1 ímpar
    assert even_odd_count(10**30) == [30, 1]
