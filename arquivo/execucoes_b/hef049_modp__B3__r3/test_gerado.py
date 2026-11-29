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
    # [R1/normal] Exemplo da docstring com expoente grande: 2^1101 mod 101
    r = modp(1101, 101)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 2^0 mod 101
    r = modp(0, 101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 2^3 mod 11
    r = modp(3, 11)
    assert type(r).__name__ == 'int'
    assert r == 8


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 2^100 mod 101
    r = modp(100, 101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] 2^1 mod 3 (expoente 1 logo após o zero)
    r = modp(1, 3)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/normal] 2^2 mod 7
    r = modp(2, 7)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c8_r1():
    # [R1/normal] 2^4 mod 3 (resultado reduzido pelo módulo)
    r = modp(4, 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/normal] 2^10 mod 1000 (potência redução exata)
    r = modp(10, 1000)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c10_r1():
    # [R1/normal] 2^5 mod 2 resulta em zero
    r = modp(5, 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Passagem de n e p como argumentos nomeados
    r = modp(n=6, p=13)
    assert type(r).__name__ == 'int'
    assert r == 12


def test_c12_r1():
    # [R1/fronteira] Módulo p = 1: qualquer resultado módulo 1 é zero
    r = modp(3, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Módulo p = 2 com expoente zero
    r = modp(0, 2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c14_r1():
    # [R1/fronteira] Expoente n = 1 com módulo 2
    r = modp(1, 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] Potência que coincide exatamente com o módulo: 2^3 mod 8 = 0
    r = modp(3, 8)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Logo antes da potência atingir o módulo: 2^2 mod 5 = 4
    r = modp(2, 5)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c17_r1():
    # [R1/fronteira] Logo após atingir o módulo: 2^4 mod 5 = 1
    r = modp(4, 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Expoente zero com módulo grande
    r = modp(0, 1000000007)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Módulo primo grande com expoente moderado
    r = modp(30, 1000000007)
    assert type(r).__name__ == 'int'
    assert r == 73741817


def test_c21_r1():
    # [R1/invalida] Módulo negativo: fora do domínio descrito
    r = modp(3, -5)
    assert type(r).__name__ == 'int'
    assert r == -2
