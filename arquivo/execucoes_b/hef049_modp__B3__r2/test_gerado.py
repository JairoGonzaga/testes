"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef049_modp."""

import math

import pytest

from alvo import modp


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 5
    r = modp(3, 5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 2^1101 mod 101 com expoente grande
    r = modp(1101, 101)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11
    r = modp(3, 11)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101
    r = modp(100, 101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c5_r1():
    # [R1/fronteira] Expoente zero: 2^0 mod 101 deve ser 1 (exemplo da docstring)
    r = modp(0, 101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Expoente zero com módulo pequeno
    r = modp(0, 2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/fronteira] Expoente um: 2^1 mod 3
    r = modp(1, 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c8_r1():
    # [R1/fronteira] Módulo 2 com expoente 1
    r = modp(1, 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] Módulo 2 com expoente 5
    r = modp(5, 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Resultado que é exatamente o módulo menos um: 2^4 mod 17 = 16 - 1 ajustado
    r = modp(4, 17)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c11_r1():
    # [R1/fronteira] Potência de 2 igual ao módulo: 2^3 mod 8 deve dar 0
    r = modp(3, 8)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Potência pouco abaixo do módulo: 2^2 mod 5 sem redução
    r = modp(2, 5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c13_r1():
    # [R1/fronteira] Potência logo acima do módulo: 2^4 mod 7 com redução
    r = modp(4, 7)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/normal] Módulo primo pequeno com expoente médio: 2^10 mod 1000
    r = modp(10, 1000)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c15_r1():
    # [R1/normal] Módulo composto: 2^6 mod 9
    r = modp(6, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] Expoente igual ao módulo: 2^7 mod 7
    r = modp(7, 7)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c17_r1():
    # [R1/normal] Módulo grande com expoente moderado: 2^20 mod 1000003
    r = modp(20, 1000003)
    assert type(r).__name__ == 'int'
    assert r == 48573


def test_c18_r1():
    # [R1/normal] Passagem de n e p como argumentos nomeados
    r = modp(n=3, p=5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Expoente zero com módulo grande
    r = modp(0, 1000000007)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/normal] Expoente 2 com módulo 3
    r = modp(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/normal] Expoente 9 com módulo 13
    r = modp(9, 13)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c22_r1():
    # [R1/normal] Expoente 12 com módulo 4097
    r = modp(12, 4097)
    assert type(r).__name__ == 'int'
    assert r == 4096
