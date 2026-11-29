"""Testes gerados pela condição B (agente) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: inteiros coprimos resultam em MDC 1
    assert greatest_common_divisor(3, 5) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    assert greatest_common_divisor(25, 15) == 5


def test_c3_r1():
    # [R1/normal] Ordem dos argumentos invertida produz o mesmo MDC
    assert greatest_common_divisor(15, 25) == 5


def test_c4_r1():
    # [R1/normal] Um dos argumentos é múltiplo do outro: o MDC é o menor deles
    assert greatest_common_divisor(12, 4) == 4


def test_c5_r1():
    # [R1/normal] Números iguais: o MDC é o próprio número
    assert greatest_common_divisor(7, 7) == 7


def test_c6_r1():
    # [R1/fronteira] Zero como um dos argumentos: MDC(0, n) é n
    assert greatest_common_divisor(0, 9) == 9


def test_c7_r1():
    # [R1/fronteira] Zero como segundo argumento: MDC(n, 0) é n
    assert greatest_common_divisor(9, 0) == 9


def test_c8_r1():
    # [R1/fronteira] Ambos os argumentos iguais a 1
    assert greatest_common_divisor(1, 1) == 1


def test_c9_r1():
    # [R1/fronteira] Um argumento igual a 1 sempre resulta em 1
    assert greatest_common_divisor(1, 97) == 1


def test_c10_r1():
    # [R1/normal] Números grandes com fator comum conhecido
    assert greatest_common_divisor(1071, 462) == 21
