"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef155_even_odd_count."""

import math

import pytest

from alvo import even_odd_count


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com número negativo: -12 tem 1 par (2) e 1 ímpar (1)
    r = even_odd_count(-12)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 123 tem 1 par (2) e 2 ímpares (1, 3)
    r = even_odd_count(123)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c3_r1():
    # [R1/normal] Um único dígito par
    r = even_odd_count(4)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c4_r1():
    # [R1/normal] Um único dígito ímpar
    r = even_odd_count(7)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c5_r1():
    # [R1/normal] Todos os dígitos pares
    r = even_odd_count(248)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 0)


def test_c6_r1():
    # [R1/normal] Todos os dígitos ímpares
    r = even_odd_count(135)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 3)


def test_c7_r1():
    # [R1/normal] Número negativo com todos dígitos pares
    r = even_odd_count(-246)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 0)


def test_c8_r1():
    # [R1/normal] Número negativo com todos dígitos ímpares
    r = even_odd_count(-31)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 2)


def test_c9_r1():
    # [R1/normal] Dígitos repetidos pares e ímpares misturados
    r = even_odd_count(1122)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 2)


def test_c10_r1():
    # [R1/normal] Zero como dígito par (único dígito 0)
    r = even_odd_count(0)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c11_r1():
    # [R1/fronteira] Zero no meio de um número contando como par
    r = even_odd_count(101)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)


def test_c12_r1():
    # [R1/fronteira] Número de dois dígitos, limite inferior de dois dígitos
    r = even_odd_count(10)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c13_r1():
    # [R1/fronteira] Número de dois dígitos, valor 99 (todos ímpares)
    r = even_odd_count(99)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 2)


def test_c14_r1():
    # [R1/fronteira] Limite de um para dois dígitos: 9 (ímpar) versus 10 testado em C12
    r = even_odd_count(9)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c15_r1():
    # [R1/fronteira] Limite de dígitos: número de três dígitos 100 com zeros pares
    r = even_odd_count(100)
    assert type(r).__name__ == 'tuple'
    assert r == (2, 1)


def test_c16_r1():
    # [R1/fronteira] Negativo de um dígito ímpar
    r = even_odd_count(-1)
    assert type(r).__name__ == 'tuple'
    assert r == (0, 1)


def test_c17_r1():
    # [R1/fronteira] Negativo de um dígito par
    r = even_odd_count(-2)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 0)


def test_c18_r1():
    # [R1/normal] Número com muitos dígitos (sete dígitos)
    r = even_odd_count(1234567)
    assert type(r).__name__ == 'tuple'
    assert r == (3, 4)


def test_c19_r1():
    # [R1/normal] Número longo com dígitos pares e ímpares alternados
    r = even_odd_count(2468135)
    assert type(r).__name__ == 'tuple'
    assert r == (4, 3)


def test_c20_r1():
    # [R1/normal] Negativo com zeros e dígitos ímpares
    r = even_odd_count(-1907)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 3)


def test_c21_r1():
    # [R1/invalida] Entrada não inteira (float): as regras não definem o comportamento, então o caso verifica apenas que não há retorno válido sem exceção não documentada
    r = even_odd_count(12.5)
    assert type(r).__name__ == 'tuple'
    assert r == (1, 1)


def test_c22_r1():
    # [R1/invalida] Entrada do tipo string, fora do domínio inteiro
    r = even_odd_count('123')
    assert type(r).__name__ == 'tuple'
    assert r == (1, 2)
