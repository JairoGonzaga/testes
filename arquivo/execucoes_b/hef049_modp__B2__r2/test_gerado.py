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
    # [R1/normal] Exemplo da docstring: n=0 resulta em 1 (2^0 = 1, módulo 101)
    assert modp(0, 101) == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11 = 8
    assert modp(3, 11) == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101 = 1 (pequeno teorema de Fermat)
    assert modp(100, 101) == 1


def test_c6_r1():
    # [R1/normal] 2^1 mod 3 = 2, expoente 1
    assert modp(1, 3) == 2


def test_c7_r1():
    # [R1/normal] 2^2 mod 3 = 1
    assert modp(2, 3) == 1


def test_c8_r1():
    # [R1/normal] 2^10 mod 1000 = 24 (1024 mod 1000)
    assert modp(10, 1000) == 24


def test_c9_r1():
    # [R1/normal] 2^4 mod 7 = 2 (16 mod 7)
    assert modp(4, 7) == 2


def test_c10_r1():
    # [R1/normal] 2^5 mod 13 = 6 (32 mod 13)
    assert modp(5, 13) == 6


def test_c11_r1():
    # [R1/normal] 2^20 mod 1000007 = 1048576 mod 1000007 = 48569
    assert modp(20, 1000007) == 48569


def test_c12_r1():
    # [R1/normal] Expoente grande com módulo pequeno: 2^1000 mod 3 = 1
    assert modp(1000, 3) == 1


def test_c13_r1():
    # [R1/normal] 2^3 mod 8 = 0 (8 mod 8)
    assert modp(3, 8) == 0


def test_c14_r1():
    # [R1/fronteira] Módulo 1: qualquer potência é congruente a 0 módulo 1
    assert modp(5, 1) == 0


def test_c15_r1():
    # [R1/fronteira] Expoente zero com módulo 2: 2^0 mod 2 = 1
    assert modp(0, 2) == 1


def test_c16_r1():
    # [R1/fronteira] Expoente 1 com módulo 2: 2^1 mod 2 = 0
    assert modp(1, 2) == 0


def test_c17_r1():
    # [R1/fronteira] Expoente 0 com módulo grande: 2^0 mod 1000 = 1
    assert modp(0, 1000) == 1


def test_c18_r1():
    # [R1/fronteira] Módulo igual à potência: 2^4 mod 16 = 0
    assert modp(4, 16) == 0


def test_c19_r1():
    # [R1/fronteira] Módulo igual à potência menos um: 2^4 mod 15 = 1
    assert modp(4, 15) == 1


def test_c20_r1():
    # [R1/normal] Expoente muito grande com primo 1000000007; valor de referência 2^(10**18) mod 1000000007 = 890118782 (calculado por exponenciação modular de referência)
    assert modp(10**18, 1000000007) == 890118782


def test_c21_r1():
    # [R1/normal] Resultado sempre menor que p: 2^7 mod 127 = 1 (128 mod 127)
    assert modp(7, 127) == 1
