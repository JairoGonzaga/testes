"""Testes gerados pela condição B (agente) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Números primos entre si retornam 1 (exemplo da docstring: MDC(3, 5))
    assert greatest_common_divisor(3, 5) == 1


def test_c2_r1():
    # [R1/normal] MDC de números com fator comum retorna o maior divisor comum (exemplo da docstring: MDC(25, 15))
    assert greatest_common_divisor(25, 15) == 5


def test_c3_r1():
    # [R1/normal] Ordem dos argumentos não altera o resultado (MDC(15, 25))
    assert greatest_common_divisor(15, 25) == 5


def test_c4_r1():
    # [R1/normal] Quando um número divide o outro, o MDC é o menor deles (MDC(12, 36))
    assert greatest_common_divisor(12, 36) == 12


def test_c5_r1():
    # [R1/normal] MDC de números iguais é o próprio número (MDC(7, 7))
    assert greatest_common_divisor(7, 7) == 7


def test_c6_r1():
    # [R1/normal] MDC de números grandes com fator comum composto (MDC(1071, 462))
    assert greatest_common_divisor(1071, 462) == 21


def test_c7_r1():
    # [R1/fronteira] Um dos argumentos igual a 1 resulta em 1 (MDC(1, 99))
    assert greatest_common_divisor(1, 99) == 1


def test_c8_r1():
    # [R1/fronteira] Ambos os argumentos iguais a 1 resultam em 1 (MDC(1, 1))
    assert greatest_common_divisor(1, 1) == 1


def test_c9_r1():
    # [R1/fronteira] Zero como um dos argumentos resulta no outro número (MDC(0, 8))
    assert greatest_common_divisor(0, 8) == 8


def test_c10_r1():
    # [R1/fronteira] Zero como segundo argumento resulta no primeiro número (MDC(8, 0))
    assert greatest_common_divisor(8, 0) == 8


def test_c11_r1():
    # [R1/fronteira] Números grandes sem limite prático de tamanho (MDC(10**30, 10**15))
    assert greatest_common_divisor(10**30, 10**15) == 10**15
