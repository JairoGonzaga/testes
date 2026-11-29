"""Testes gerados pela condição B (agente) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem 1 dígito par (2) e 1 ímpar (1), o sinal é ignorado
    assert even_odd_count(-12) == [1, 1]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com número positivo: 123 tem 1 par (2) e 2 ímpares (1 e 3)
    assert even_odd_count(123) == [1, 2]


def test_c3_r1():
    # [R1/normal] Número positivo com todos os dígitos pares: 2468 tem 4 pares e 0 ímpares
    assert even_odd_count(2468) == [4, 0]


def test_c4_r1():
    # [R1/normal] Número positivo com todos os dígitos ímpares: 1357 tem 0 pares e 4 ímpares
    assert even_odd_count(1357) == [0, 4]


def test_c5_r1():
    # [R1/normal] Número negativo com todos os dígitos pares: -2468 tem 4 pares e 0 ímpares, sinal ignorado
    assert even_odd_count(-2468) == [4, 0]


def test_c6_r1():
    # [R1/normal] Número negativo com todos os dígitos ímpares: -1357 tem 0 pares e 4 ímpares, sinal ignorado
    assert even_odd_count(-1357) == [0, 4]


def test_c7_r1():
    # [R1/fronteira] Zero é um único dígito par: 0 tem 1 par e 0 ímpares
    assert even_odd_count(0) == [1, 0]


def test_c8_r1():
    # [R1/fronteira] Dígito único ímpar positivo: 7 tem 0 pares e 1 ímpar
    assert even_odd_count(7) == [0, 1]


def test_c9_r1():
    # [R1/fronteira] Dígito único par negativo: -8 tem 1 par e 0 ímpares, sinal ignorado
    assert even_odd_count(-8) == [1, 0]


def test_c10_r1():
    # [R1/fronteira] Dígito único ímpar negativo: -5 tem 0 pares e 1 ímpar, sinal ignorado
    assert even_odd_count(-5) == [0, 1]


def test_c11_r1():
    # [R1/normal] Número com zeros internos: 1002 tem 3 pares (0, 0, 2) e 1 ímpar (1)
    assert even_odd_count(1002) == [3, 1]


def test_c12_r1():
    # [R1/normal] Número com dígitos repetidos de ambas as paridades: 11223344 tem 4 pares e 4 ímpares
    assert even_odd_count(11223344) == [4, 4]


def test_c13_r1():
    # [R1/fronteira] Inteiro grande com muitos dígitos (10**30 tem 31 dígitos: um '1' seguido de 30 zeros), contando 30 pares e 1 ímpar
    assert even_odd_count(10**30) == [30, 1]
