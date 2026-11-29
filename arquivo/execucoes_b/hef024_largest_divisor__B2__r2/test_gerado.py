"""Testes gerados pela condição B2 (agente v2) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior divisor próprio de 15 é 5
    assert largest_divisor(15) == 5


def test_c2_r1():
    # [R1/normal] Menor número composto com divisor próprio: 4 -> 2
    assert largest_divisor(4) == 2


def test_c3_r1():
    # [R1/normal] 6 divisível por 3 e 2; maior divisor menor que 6 é 3
    assert largest_divisor(6) == 3


def test_c4_r1():
    # [R1/normal] 8 -> maior divisor próprio é 4
    assert largest_divisor(8) == 4


def test_c5_r1():
    # [R1/normal] 9 -> maior divisor próprio é 3
    assert largest_divisor(9) == 3


def test_c6_r1():
    # [R1/normal] 10 -> maior divisor próprio é 5
    assert largest_divisor(10) == 5


def test_c7_r1():
    # [R1/normal] 12 -> maior divisor próprio é 6
    assert largest_divisor(12) == 6


def test_c8_r1():
    # [R1/normal] 100 -> maior divisor próprio é 50
    assert largest_divisor(100) == 50


def test_c9_r1():
    # [R1/normal] 97 primo -> único divisor próprio é 1
    assert largest_divisor(97) == 1


def test_c10_r1():
    # [R1/normal] 2 primo -> divisor próprio é 1
    assert largest_divisor(2) == 1


def test_c11_r1():
    # [R1/normal] 1000 -> maior divisor próprio é 500
    assert largest_divisor(1000) == 500


def test_c12_r1():
    # [R1/normal] 21 -> maior divisor próprio é 7
    assert largest_divisor(21) == 7


def test_c13_r1():
    # [R1/normal] 49 quadrado de primo -> maior divisor próprio é 7
    assert largest_divisor(49) == 7


def test_c14_r1():
    # [R1/normal] 1024 potência de 2 -> maior divisor próprio é 512
    assert largest_divisor(1024) == 512


def test_c15_r1():
    # [R1/normal] 3 primo ímpar pequeno -> divisor próprio é 1
    assert largest_divisor(3) == 1


def test_c16_r1():
    # [R1/normal] entrada grande: 10**6 -> maior divisor próprio é 500000
    assert largest_divisor(10**6) == 500000


def test_c17_r1():
    # [R1/fronteira] Limite inferior do domínio mais próximo: n=2 (menor n com divisor próprio não trivial ausente, resultado 1)
    assert largest_divisor(2) == 1


def test_c18_r1():
    # [R1/fronteira] n=3 (um acima do limite): resultado 1, resultado sempre menor que n
    assert largest_divisor(3) == 1


def test_c19_r1():
    # [R1/fronteira] Verifica que o resultado é estritamente menor que n para n=4
    assert largest_divisor(4) == 2


def test_c20_r1():
    # [R1/fronteira] Verifica que o resultado é estritamente menor que n para n=25
    assert largest_divisor(25) == 5


def test_c21_r1():
    # [R1/fronteira] n=1: não há divisor próprio menor que 1 com resto zero além de 0; caso de fronteira inferior do inteiro positivo
    with pytest.raises(ValueError):
        largest_divisor(1)
