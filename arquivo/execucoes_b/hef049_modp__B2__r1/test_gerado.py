"""Testes gerados pela condição B2 (agente v2) para hef049_modp."""

import math

import pytest

from alvo import modp


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 5 = 3
    assert modp(3, 5) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com expoente grande: 2^1101 mod 101 = 2
    assert modp(1101, 101) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring com expoente zero: 2^0 mod 101 = 1
    assert modp(0, 101) == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11 = 8
    assert modp(3, 11) == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101 = 1
    assert modp(100, 101) == 1


def test_c6_r1():
    # [R1/normal] Expoente 1: 2^1 mod 7 = 2
    assert modp(1, 7) == 2


def test_c7_r1():
    # [R1/normal] 2^2 mod 3 = 1
    assert modp(2, 3) == 1


def test_c8_r1():
    # [R1/normal] 2^10 mod 1000 = 24 (1024 mod 1000)
    assert modp(10, 1000) == 24


def test_c9_r1():
    # [R1/normal] 2^5 mod 7 = 4 (32 mod 7)
    assert modp(5, 7) == 4


def test_c10_r1():
    # [R1/normal] 2^4 mod 17 = 16 (16 mod 17)
    assert modp(4, 17) == 16


def test_c11_r1():
    # [R1/normal] 2^8 mod 13 = 9 (256 mod 13)
    assert modp(8, 13) == 9


def test_c12_r1():
    # [R1/normal] 2^20 mod 1000007 = 48573 (1048576 mod 1000007)
    assert modp(20, 1000007) == 48573


def test_c13_r1():
    # [R1/normal] Expoente grande com módulo pequeno: 2^1000 mod 3 = 1
    assert modp(1000, 3) == 1


def test_c14_r1():
    # [R1/normal] Expoente grande com módulo primo grande: 2^200 mod 1000000007
    assert modp(200, 1000000007) == (2**200) % 1000000007


def test_c15_r1():
    # [R1/fronteira] Módulo 2 (menor módulo não trivial): 2^n mod 2 = 0 para n >= 1
    assert modp(5, 2) == 0


def test_c16_r1():
    # [R1/fronteira] Módulo 1: qualquer potência módulo 1 é 0
    assert modp(0, 1) == 0


def test_c17_r1():
    # [R1/fronteira] Expoente 0 com módulo 2: 2^0 mod 2 = 1
    assert modp(0, 2) == 1


def test_c18_r1():
    # [R1/fronteira] Resultado menor que p: 2^2 mod 5 = 4 (menor que o módulo 5)
    assert modp(2, 5) == 4


def test_c19_r1():
    # [R1/fronteira] Potência igual ao módulo: 2^4 mod 16 = 0
    assert modp(4, 16) == 0


def test_c20_r1():
    # [R1/fronteira] Potência logo acima do módulo: 2^5 mod 16 = 0
    assert modp(5, 16) == 0


def test_c21_r1():
    # [R1/fronteira] Potência logo abaixo do módulo: 2^3 mod 9 = 8 (8 < 9)
    assert modp(3, 9) == 8
