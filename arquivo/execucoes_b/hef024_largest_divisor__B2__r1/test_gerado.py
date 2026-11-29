"""Testes gerados pela condição B2 (agente v2) para hef024_largest_divisor."""

import math

import pytest

from alvo import largest_divisor


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: maior divisor de 15 menor que 15 é 5
    assert largest_divisor(15) == 5


def test_c2_r1():
    # [R1/normal] Número primo: único divisor próprio é 1
    assert largest_divisor(7) == 1


def test_c3_r1():
    # [R1/normal] Maior divisor de 2 menor que 2 é 1
    assert largest_divisor(2) == 1


def test_c4_r1():
    # [R1/normal] Maior divisor de 3 menor que 3 é 1
    assert largest_divisor(3) == 1


def test_c5_r1():
    # [R1/normal] Maior divisor de 4 menor que 4 é 2
    assert largest_divisor(4) == 2


def test_c6_r1():
    # [R1/normal] Maior divisor de 6 menor que 6 é 3
    assert largest_divisor(6) == 3


def test_c7_r1():
    # [R1/normal] Maior divisor de 8 menor que 8 é 4
    assert largest_divisor(8) == 4


def test_c8_r1():
    # [R1/normal] Maior divisor de 9 menor que 9 é 3
    assert largest_divisor(9) == 3


def test_c9_r1():
    # [R1/normal] Maior divisor de 12 menor que 12 é 6
    assert largest_divisor(12) == 6


def test_c10_r1():
    # [R1/normal] Maior divisor de 100 menor que 100 é 50
    assert largest_divisor(100) == 50


def test_c11_r1():
    # [R1/normal] Maior divisor de 97 (primo) menor que 97 é 1
    assert largest_divisor(97) == 1


def test_c12_r1():
    # [R1/normal] Maior divisor de 49 menor que 49 é 7
    assert largest_divisor(49) == 7


def test_c13_r1():
    # [R1/normal] Maior divisor de 1000 menor que 1000 é 500
    assert largest_divisor(1000) == 500


def test_c14_r1():
    # [R1/normal] Maior divisor de 1024 menor que 1024 é 512
    assert largest_divisor(1024) == 512


def test_c15_r1():
    # [R1/normal] Maior divisor de 21 menor que 21 é 7
    assert largest_divisor(21) == 7


def test_c16_r1():
    # [R1/normal] Maior divisor de 35 menor que 35 é 7
    assert largest_divisor(35) == 7


def test_c17_r1():
    # [R1/normal] Maior divisor de 27 menor que 27 é 9
    assert largest_divisor(27) == 9


def test_c18_r1():
    # [R1/normal] Maior divisor de 30 menor que 30 é 15
    assert largest_divisor(30) == 15


def test_c19_r1():
    # [R1/fronteira] Limite inferior do domínio positivo: n=2 retorna 1, o menor valor possível
    assert largest_divisor(2) == 1


def test_c20_r1():
    # [R1/fronteira] Valor grande: 10**6 é divisível por 2 e o maior divisor próprio é 500000
    assert largest_divisor(1000000) == 500000


def test_c21_r1():
    # [R1/fronteira] Resultado sempre estritamente menor que n: para n=10 o resultado é 5 e não 10
    assert largest_divisor(10) == 5


def test_c22_r1():
    # [R1/fronteira] Número muito grande e primo (2**31-1 é primo de Mersenne): resultado é 1
    assert largest_divisor(2147483647) == 1
