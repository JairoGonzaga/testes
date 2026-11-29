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
    # [R1/normal] Exemplo da docstring: expoente zero resulta em 1 (2^0 = 1, módulo 101)
    assert modp(0, 101) == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11 = 8
    assert modp(3, 11) == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101 = 1 (pequeno teorema de Fermat)
    assert modp(100, 101) == 1


def test_c6_r1():
    # [R1/normal] 2^1 mod 5 = 2, menor expoente positivo
    assert modp(1, 5) == 2


def test_c7_r1():
    # [R1/normal] 2^2 mod 7 = 4, expoente pequeno sem redução
    assert modp(2, 7) == 4


def test_c8_r1():
    # [R1/normal] 2^10 mod 1000 = 24 (1024 reduzido módulo 1000)
    assert modp(10, 1000) == 24


def test_c9_r1():
    # [R1/normal] 2^5 mod 3 = 2 (32 mod 3)
    assert modp(5, 3) == 2


def test_c10_r1():
    # [R1/normal] 2^4 mod 16 = 0, módulo que divide a potência
    assert modp(4, 16) == 0


def test_c11_r1():
    # [R1/normal] 2^62 mod 1000000007 com resultado conhecido
    assert modp(62, 1000000007) == 2**62 % 1000000007


def test_c12_r1():
    # [R1/normal] Expoente muito grande com módulo pequeno: 2^(10**18) mod 7 (2^3 ≡ 1 mod 7, e 10**18 é múltiplo de 3? 10**18 mod 3 = 1, logo 2^(10**18) ≡ 2 mod 7)
    assert modp(10**18, 7) == 2


def test_c13_r1():
    # [R1/normal] Módulo 2: qualquer potência de 2 com expoente positivo é 0 módulo 2
    assert modp(5, 2) == 0


def test_c14_r1():
    # [R1/fronteira] Expoente zero com módulo 2: 2^0 mod 2 = 1
    assert modp(0, 2) == 1


def test_c15_r1():
    # [R1/fronteira] Módulo 1: qualquer valor módulo 1 é 0
    assert modp(0, 1) == 0


def test_c16_r1():
    # [R1/fronteira] Módulo 1 com expoente positivo: 2^10 mod 1 = 0
    assert modp(10, 1) == 0


def test_c17_r1():
    # [R1/fronteira] Limite: 2^(p-1) mod p = 1 para p primo, p=13
    assert modp(12, 13) == 1


def test_c18_r1():
    # [R1/fronteira] Limite do lado oposto: 2^(p-2) mod p para p=13 não é 1
    assert modp(11, 13) == 2**11 % 13


def test_c19_r1():
    # [R1/fronteira] Expoente 1 com módulo grande: 2^1 mod 10**9+7 = 2
    assert modp(1, 10**9+7) == 2


def test_c20_r1():
    # [R1/fronteira] Expoente igual ao módulo menos um com módulo 3: 2^2 mod 3 = 1
    assert modp(2, 3) == 1


def test_c21_r1():
    # [R1/invalida] Módulo zero: operação de módulo por zero não é definida
    with pytest.raises(ZeroDivisionError):
        modp(3, 0)


def test_c22_r1():
    # [R1/invalida] Expoente negativo: a docstring não define 2^n para n negativo
    with pytest.raises(ValueError):
        modp(-1, 5)
