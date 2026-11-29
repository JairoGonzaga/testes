"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem dígitos 1 (ímpar) e 2 (par)
    r = even_odd_count(-12)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem 2 ímpares (1, 3) e 1 par (2)
    r = even_odd_count(123)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c3_r1():
    # [R1/normal] Número de um único dígito par
    r = even_odd_count(4)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c4_r1():
    # [R1/normal] Número de um único dígito ímpar
    r = even_odd_count(7)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c5_r1():
    # [R1/normal] Todos os dígitos pares
    r = even_odd_count(2468)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 0)


def test_c6_r1():
    # [R1/normal] Todos os dígitos ímpares
    r = even_odd_count(1357)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 4)


def test_c7_r1():
    # [R1/normal] Número negativo com dígitos pares, verifica que o sinal não conta como dígito
    r = even_odd_count(-24)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 0)


def test_c8_r1():
    # [R1/normal] Número negativo de um dígito ímpar
    r = even_odd_count(-5)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c9_r1():
    # [R1/normal] Dígito zero deve contar como par
    r = even_odd_count(10)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c10_r1():
    # [R1/normal] Zero isolado é um dígito par
    r = even_odd_count(0)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c11_r1():
    # [R1/normal] Zeros repetidos contam todos como pares
    r = even_odd_count(1000)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 1)


def test_c12_r1():
    # [R1/normal] Dígitos repetidos são contados individualmente
    r = even_odd_count(1111)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 4)


def test_c13_r1():
    # [R1/normal] Mistura de pares e ímpares em número de comprimento médio
    r = even_odd_count(98765)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 3)


def test_c15_r1():
    # [R1/fronteira] Maior número de dois dígitos (limite superior do comprimento)
    r = even_odd_count(99)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 2)


def test_c16_r1():
    # [R1/fronteira] Limite entre um e dois dígitos, valor 9 (último de um dígito)
    r = even_odd_count(9)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c17_r1():
    # [R1/fronteira] Limite entre um e dois dígitos, valor 1 (menor número positivo)
    r = even_odd_count(1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c18_r1():
    # [R1/fronteira] Negativo de um dígito no limite, -1
    r = even_odd_count(-1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c19_r1():
    # [R1/fronteira] Negativo com zero em posição interna
    r = even_odd_count(-101)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c20_r1():
    # [R1/fronteira] Número com zero final e dígito ímpar inicial
    r = even_odd_count(30)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c21_r1():
    # [R1/fronteira] Número com 3 dígitos no limite inferior do comprimento de 3
    r = even_odd_count(100)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 1)


def test_c22_r1():
    # [R1/fronteira] Número com 3 dígitos no limite superior do comprimento de 3
    r = even_odd_count(999)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 3)


def test_c23_r1():
    # [R1/invalida] Entrada não inteira (float) fora do domínio descrito
    r = even_odd_count(12.5)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c24_r1():
    # [R1/invalida] Entrada do tipo string fora do domínio (inteiro)
    r = even_odd_count('123')
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)
