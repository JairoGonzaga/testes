"""Testes gerados pela condição B2 (agente v2) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem dígitos 1 (ímpar) e 2 (par), resultado (1, 1)
    assert even_odd_count(-12) == (1, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem dígitos 1, 2, 3 com um par e dois ímpares, resultado (1, 2)
    assert even_odd_count(123) == (1, 2)


def test_c3_r1():
    # [R1/normal] Número positivo somente com dígitos pares: 2468 gera (4, 0)
    assert even_odd_count(2468) == (4, 0)


def test_c4_r1():
    # [R1/normal] Número positivo somente com dígitos ímpares: 13579 gera (0, 5)
    assert even_odd_count(13579) == (0, 5)


def test_c5_r1():
    # [R1/normal] Negativo somente com dígitos pares: -2468 gera (4, 0), o sinal não conta como dígito
    assert even_odd_count(-2468) == (4, 0)


def test_c6_r1():
    # [R1/normal] Negativo somente com dígitos ímpares: -13579 gera (0, 5)
    assert even_odd_count(-13579) == (0, 5)


def test_c7_r1():
    # [R1/normal] Mistura de pares e ímpares em número positivo: 1234 tem 2 pares e 2 ímpares
    assert even_odd_count(1234) == (2, 2)


def test_c8_r1():
    # [R1/normal] Mistura em número negativo: -9876 tem 2 pares (8, 6) e 2 ímpares (9, 7)
    assert even_odd_count(-9876) == (2, 2)


def test_c9_r1():
    # [R1/normal] Número com zeros: 1001 tem dígitos 1, 0, 0, 1, sendo 2 pares (zeros) e 2 ímpares
    assert even_odd_count(1001) == (2, 2)


def test_c10_r1():
    # [R1/normal] Número com muitos dígitos ímpares e um par: 37519 tem 1 par (no caso nenhum par?) — dígitos 3,7,5,1,9 são todos ímpares, resultado (0, 5)
    assert even_odd_count(37519) == (0, 5)


def test_c11_r1():
    # [R1/normal] Número grande com dígitos variados: 24680135 tem 4 pares e 4 ímpares
    assert even_odd_count(24680135) == (4, 4)


def test_c12_r1():
    # [R1/normal] Número de um dígito par: 8 gera (1, 0)
    assert even_odd_count(8) == (1, 0)


def test_c13_r1():
    # [R1/normal] Número de um dígito ímpar: 7 gera (0, 1)
    assert even_odd_count(7) == (0, 1)


def test_c14_r1():
    # [R1/normal] Número de um dígito negativo par: -4 gera (1, 0)
    assert even_odd_count(-4) == (1, 0)


def test_c15_r1():
    # [R1/normal] Número de um dígito negativo ímpar: -3 gera (0, 1)
    assert even_odd_count(-3) == (0, 1)


def test_c16_r1():
    # [R1/fronteira] Zero: o dígito 0 é par, resultado (1, 0)
    assert even_odd_count(0) == (1, 0)


def test_c17_r1():
    # [R1/fronteira] Limite de um dígito: 9 é o maior dígito de um algarismo e é ímpar, resultado (0, 1)
    assert even_odd_count(9) == (0, 1)


def test_c18_r1():
    # [R1/fronteira] Limite de dois dígitos: 10 tem dígitos 1 (ímpar) e 0 (par), resultado (1, 1)
    assert even_odd_count(10) == (1, 1)


def test_c19_r1():
    # [R1/fronteira] Limite de dois dígitos: 99 tem dois dígitos ímpares, resultado (0, 2)
    assert even_odd_count(99) == (0, 2)


def test_c20_r1():
    # [R1/fronteira] Negativo com zero: -10 tem dígitos 1 e 0, resultado (1, 1)
    assert even_odd_count(-10) == (1, 1)


def test_c21_r1():
    # [R1/normal] Número de três dígitos com zeros internos: 505 tem 5, 0, 5, resultado (1, 2)
    assert even_odd_count(505) == (1, 2)


def test_c22_r1():
    # [R1/normal] Número com um único par entre ímpares: -135 tem 0 pares e 3 ímpares, resultado (0, 3)
    assert even_odd_count(-135) == (0, 3)


def test_c23_r1():
    # [R1/normal] Número grande com dígitos repetidos: 222333 tem 3 pares e 3 ímpares
    assert even_odd_count(222333) == (3, 3)


def test_c24_r1():
    # [R1/invalida] Entrada do tipo float não é inteiro, a especificação define que a entrada é um inteiro
    with pytest.raises(TypeError):
        even_odd_count(12.5)


def test_c25_r1():
    # [R1/invalida] Entrada do tipo string não é inteiro
    with pytest.raises(TypeError):
        even_odd_count('123')
