"""Testes gerados pela condição B2 (agente v2) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem dígitos 1 (ímpar) e 2 (par), resultado (1, 1)
    assert even_odd_count(-12) == (1, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem 2 ímpares (1, 3) e 1 par (2), resultado (1, 2)
    assert even_odd_count(123) == (1, 2)


def test_c3_r1():
    # [R1/normal] Número positivo somente com dígitos pares
    assert even_odd_count(246) == (3, 0)


def test_c4_r1():
    # [R1/normal] Número positivo somente com dígitos ímpares
    assert even_odd_count(1357) == (0, 4)


def test_c5_r1():
    # [R1/normal] Negativo com dígitos pares e ímpares; o sinal não conta como dígito
    assert even_odd_count(-2468) == (4, 0)


def test_c6_r1():
    # [R1/normal] Negativo com dígitos ímpares; o sinal de menos não é contabilizado
    assert even_odd_count(-135) == (0, 3)


def test_c7_r1():
    # [R1/normal] Mistura de dígitos pares e ímpares em número de 5 dígitos
    assert even_odd_count(12345) == (2, 3)


def test_c8_r1():
    # [R1/normal] Mistura em número de 6 dígitos com dígitos repetidos
    assert even_odd_count(112233) == (2, 4)


def test_c9_r1():
    # [R1/normal] Dígitos pares repetidos, sem ímpares
    assert even_odd_count(8888) == (4, 0)


def test_c10_r1():
    # [R1/normal] Dígitos ímpares repetidos, sem pares
    assert even_odd_count(999) == (0, 3)


def test_c11_r1():
    # [R1/normal] Número com zeros: 0 é dígito par
    assert even_odd_count(1000) == (3, 1)


def test_c12_r1():
    # [R1/normal] Número com dígito zero intercalado entre ímpares
    assert even_odd_count(-307) == (1, 2)


def test_c13_r1():
    # [R1/normal] Número com muitos dígitos (13 dígitos) misturando pares e ímpares
    assert even_odd_count(1234567890123) == (6, 7)


def test_c14_r1():
    # [R1/normal] Número grande (potência de 10) cujo único dígito não zero é 1, e os zeros são pares
    assert even_odd_count(10**30) == (30, 1)


def test_c15_r1():
    # [R1/fronteira] Menor entrada de um dígito par: 0 tem um dígito par e nenhum ímpar
    assert even_odd_count(0) == (1, 0)


def test_c16_r1():
    # [R1/fronteira] Menor dígito ímpar positivo: 1
    assert even_odd_count(1) == (0, 1)


def test_c17_r1():
    # [R1/fronteira] Menor número de um dígito par negativo: -2
    assert even_odd_count(-2) == (1, 0)


def test_c18_r1():
    # [R1/fronteira] Maior dígito de um algarismo: 9 é ímpar
    assert even_odd_count(9) == (0, 1)


def test_c19_r1():
    # [R1/fronteira] Menor número com dois dígitos: 10 tem um par e um ímpar
    assert even_odd_count(10) == (1, 1)


def test_c20_r1():
    # [R1/fronteira] Fronteira de 3 para 4 dígitos: 999 (todos ímpares) versus 1000 (testado em C11)
    assert even_odd_count(-999) == (0, 3)


def test_c21_r1():
    # [R1/invalida] Entrada com tipo não inteiro (string) não é tratada pelas regras; deve levantar exceção de tipo
    with pytest.raises(TypeError):
        even_odd_count('123')


def test_c22_r1():
    # [R1/invalida] Entrada None não é um inteiro; deve levantar exceção de tipo
    with pytest.raises(TypeError):
        even_odd_count(None)
