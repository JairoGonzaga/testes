"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros coprimos resultam em 1
    r = greatest_common_divisor(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    r = greatest_common_divisor(25, 15)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c3_r1():
    # [R1/normal] Par com MDC 2 (12 e 8)
    r = greatest_common_divisor(12, 8)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c4_r1():
    # [R1/normal] Par com MDC 3 (9 e 6)
    r = greatest_common_divisor(9, 6)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c5_r1():
    # [R1/normal] Ordem invertida: a menor que b (4 e 10)
    r = greatest_common_divisor(4, 10)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Ordem invertida: a maior que b (10 e 4)
    r = greatest_common_divisor(10, 4)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] Um dos números divide o outro (7 e 21)
    r = greatest_common_divisor(7, 21)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c8_r1():
    # [R1/normal] Números iguais: MDC é o próprio valor (6 e 6)
    r = greatest_common_divisor(6, 6)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c9_r1():
    # [R1/normal] Par com MDC 6 (18 e 24)
    r = greatest_common_divisor(18, 24)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Par com MDC 4 (16 e 12)
    r = greatest_common_divisor(16, 12)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/fronteira] Zero como primeiro argumento: MDC(0, 5) é 5
    r = greatest_common_divisor(0, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c12_r1():
    # [R1/fronteira] Zero como segundo argumento: MDC(5, 0) é 5
    r = greatest_common_divisor(5, 0)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c13_r1():
    # [R1/fronteira] Ambos zero: MDC(0, 0) é 0
    r = greatest_common_divisor(0, 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Um dos argumentos igual a 1: MDC(1, 9) é 1
    r = greatest_common_divisor(1, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Ambos iguais a 1: MDC(1, 1) é 1
    r = greatest_common_divisor(1, 1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/fronteira] Inteiros de um dígito consecutivos (8 e 9) são coprimos
    r = greatest_common_divisor(8, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/fronteira] Potências de 2 (8 e 4) resultam na menor potência
    r = greatest_common_divisor(8, 4)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/fronteira] Ambos primos iguais (5 e 5)
    r = greatest_common_divisor(5, 5)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c19_r1():
    # [R1/normal] Números com fatores comuns múltiplos (30 e 42)
    r = greatest_common_divisor(30, 42)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c20_r1():
    # [R1/normal] Números primos distintos (13 e 7)
    r = greatest_common_divisor(13, 7)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Par onde um é múltiplo do outro com fator composto (20 e 100)
    r = greatest_common_divisor(20, 100)
    assert type(r).__name__ == 'int'
    assert r == 20


def test_c22_r1():
    # [R1/normal] Números com MDC 9 (27 e 45)
    r = greatest_common_divisor(27, 45)
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c23_r1():
    # [R1/normal] Argumentos nomeados via kwargs
    r = greatest_common_divisor(a=12, b=18)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c24_r1():
    # [R1/normal] Par com MDC 5 (15 e 35)
    r = greatest_common_divisor(15, 35)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c25_r1():
    # [R1/normal] Par com MDC 7 (14 e 21)
    r = greatest_common_divisor(14, 21)
    assert type(r).__name__ == 'int'
    assert r == 7
