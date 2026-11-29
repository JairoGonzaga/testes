"""Testes gerados pela condição B2 (agente v2) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros primos entre si retornam 1
    assert greatest_common_divisor(3, 5) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    assert greatest_common_divisor(25, 15) == 5


def test_c3_r1():
    # [R1/normal] Ordem dos argumentos invertida devolve o mesmo MDC
    assert greatest_common_divisor(15, 25) == 5


def test_c4_r1():
    # [R1/normal] MDC de 12 e 8 é 4
    assert greatest_common_divisor(12, 8) == 4


def test_c5_r1():
    # [R1/normal] MDC de 48 e 18 é 6
    assert greatest_common_divisor(48, 18) == 6


def test_c6_r1():
    # [R1/normal] MDC de 100 e 75 é 25
    assert greatest_common_divisor(100, 75) == 25


def test_c7_r1():
    # [R1/normal] MDC de 17 e 13 (ambos primos distintos) é 1
    assert greatest_common_divisor(17, 13) == 1


def test_c8_r1():
    # [R1/normal] MDC de 270 e 192 é 6
    assert greatest_common_divisor(270, 192) == 6


def test_c9_r1():
    # [R1/normal] MDC de 1071 e 462 é 21
    assert greatest_common_divisor(1071, 462) == 21


def test_c10_r1():
    # [R1/normal] Um número dividido por si mesmo: MDC(7, 7) é 7
    assert greatest_common_divisor(7, 7) == 7


def test_c11_r1():
    # [R1/normal] MDC de 9 e 27 é 9 (um divide o outro)
    assert greatest_common_divisor(9, 27) == 9


def test_c12_r1():
    # [R1/normal] MDC de 1 e 1 é 1
    assert greatest_common_divisor(1, 1) == 1


def test_c13_r1():
    # [R1/fronteira] Valor 1 com número grande retorna 1
    assert greatest_common_divisor(1, 999999) == 1


def test_c14_r1():
    # [R1/fronteira] Zero como primeiro argumento: MDC(0, n) é n
    assert greatest_common_divisor(0, 10) == 10


def test_c15_r1():
    # [R1/fronteira] Zero como segundo argumento: MDC(n, 0) é n
    assert greatest_common_divisor(10, 0) == 10


def test_c16_r1():
    # [R1/fronteira] Dois zeros: MDC(0, 0) é 0
    assert greatest_common_divisor(0, 0) == 0


def test_c17_r1():
    # [R1/normal] Números negativos: MDC(-12, 8) é 4 (resultado positivo)
    assert greatest_common_divisor(-12, 8) == 4


def test_c18_r1():
    # [R1/normal] Ambos negativos: MDC(-25, -15) é 5
    assert greatest_common_divisor(-25, -15) == 5


def test_c19_r1():
    # [R1/normal] Negativo e zero: MDC(-9, 0) é 9
    assert greatest_common_divisor(-9, 0) == 9


def test_c20_r1():
    # [R1/normal] Números grandes: MDC(10**30, 10**15) é 10**15
    assert greatest_common_divisor(10**30, 10**15) == 10**15
