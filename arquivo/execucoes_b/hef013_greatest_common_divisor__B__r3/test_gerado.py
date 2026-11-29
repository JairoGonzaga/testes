"""Testes gerados pela condição B (agente) para hef013_greatest_common_divisor."""

import math

import pytest

from alvo import greatest_common_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: MDC de inteiros coprimos (3 e 5) é 1
    assert greatest_common_divisor(3, 5) == 1


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: MDC de 25 e 15 é 5
    assert greatest_common_divisor(25, 15) == 5


def test_c3_r1():
    # [R1/normal] Um dos argumentos é múltiplo do outro: MDC(12, 4) é 4
    assert greatest_common_divisor(12, 4) == 4


def test_c4_r1():
    # [R1/normal] Ordem dos argumentos não altera o resultado: MDC(15, 25) é 5
    assert greatest_common_divisor(15, 25) == 5


def test_c5_r1():
    # [R1/normal] Números iguais: MDC(7, 7) é 7
    assert greatest_common_divisor(7, 7) == 7


def test_c6_r1():
    # [R1/normal] Valores grandes com fator comum: MDC(462, 1071) é 21
    assert greatest_common_divisor(462, 1071) == 21


def test_c7_r1():
    # [R1/fronteira] Um dos argumentos é 1: MDC(1, 97) é 1
    assert greatest_common_divisor(1, 97) == 1


def test_c8_r1():
    # [R1/fronteira] Ambos os argumentos iguais a 1: MDC(1, 1) é 1
    assert greatest_common_divisor(1, 1) == 1
