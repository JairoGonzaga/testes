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
    # [R1/normal] Mesmo par com ordem invertida deve retornar o mesmo MDC
    assert greatest_common_divisor(15, 25) == 5


def test_c4_r1():
    # [R1/normal] MDC de 48 e 18 é 6
    assert greatest_common_divisor(48, 18) == 6


def test_c5_r1():
    # [R1/normal] MDC de 17 e 13 (ambos primos distintos) é 1
    assert greatest_common_divisor(17, 13) == 1


def test_c6_r1():
    # [R1/normal] MDC de 100 e 75 é 25
    assert greatest_common_divisor(100, 75) == 25


def test_c7_r1():
    # [R1/normal] MDC de 270 e 192 é 6
    assert greatest_common_divisor(270, 192) == 6


def test_c8_r1():
    # [R1/normal] MDC de 1071 e 462 é 21
    assert greatest_common_divisor(1071, 462) == 21


def test_c9_r1():
    # [R1/normal] Um número é múltiplo do outro: MDC de 7 e 49 é 7
    assert greatest_common_divisor(7, 49) == 7


def test_c10_r1():
    # [R1/normal] MDC de 49 e 7 (ordem invertida do caso anterior) é 7
    assert greatest_common_divisor(49, 7) == 7


def test_c11_r1():
    # [R1/normal] MDC de um número com ele mesmo é o próprio número
    assert greatest_common_divisor(36, 36) == 36


def test_c12_r1():
    # [R1/normal] MDC de números grandes com fator comum conhecido
    assert greatest_common_divisor(123456, 7890) == 6


def test_c13_r1():
    # [R1/fronteira] Zero como primeiro argumento: MDC(0, b) é b
    assert greatest_common_divisor(0, 9) == 9


def test_c14_r1():
    # [R1/fronteira] Zero como segundo argumento: MDC(a, 0) é a
    assert greatest_common_divisor(14, 0) == 14


def test_c15_r1():
    # [R1/fronteira] Ambos zero: MDC(0, 0) é 0
    assert greatest_common_divisor(0, 0) == 0


def test_c16_r1():
    # [R1/fronteira] Valor unitário com número grande: MDC(1, n) é 1
    assert greatest_common_divisor(1, 999983) == 1


def test_c17_r1():
    # [R1/fronteira] Par de inteiros 1 e 1 retorna 1
    assert greatest_common_divisor(1, 1) == 1


def test_c18_r1():
    # [R1/fronteira] Inteiros muito grandes (acima de 10**30) com MDC conhecido
    assert greatest_common_divisor(10**30, 10**20) == 10**20


def test_c19_r1():
    # [R1/normal] Números com MDC 1 em potências: MDC(8, 9) é 1
    assert greatest_common_divisor(8, 9) == 1


def test_c20_r1():
    # [R1/normal] MDC de 2 e 4 é 2
    assert greatest_common_divisor(2, 4) == 2


def test_c21_r1():
    # [R1/normal] MDC de 56 e 98 é 14
    assert greatest_common_divisor(56, 98) == 14


def test_c22_r1():
    # [R1/normal] MDC de 81 e 153 é 9
    assert greatest_common_divisor(81, 153) == 9
