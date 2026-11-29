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
    # [R1/fronteira] Expoente zero: 2^0 mod 101 deve ser 1
    r = modp(0, 101)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Expoente um: 2^1 mod 5
    r = modp(1, 5)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c7_r1():
    # [R1/fronteira] Expoente dois: 2^2 mod 3
    r = modp(2, 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c8_r1():
    # [R1/fronteira] Módulo 2 com expoente zero: 2^0 mod 2
    r = modp(0, 2)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c9_r1():
    # [R1/fronteira] Módulo 2 com expoente positivo: 2^5 mod 2
    r = modp(5, 2)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Módulo 3 (menor primo ímpar): 2^4 mod 3
    r = modp(4, 3)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Módulo 1: qualquer potência módulo 1 deve dar 0
    r = modp(7, 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] Resultado exatamente igual ao módulo menos um: 2^4 mod 17 = 16 - 1 ajustado, valor limite inferior de faixa
    r = modp(4, 17)
    assert type(r).__name__ == 'int'
    assert r == 16


def test_c13_r1():
    # [R1/fronteira] Expoente igual ao módulo: 2^7 mod 7
    r = modp(7, 7)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c14_r1():
    # [R1/fronteira] Expoente um a menos que o módulo: 2^6 mod 7
    r = modp(6, 7)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/normal] Potência que estoura o módulo várias vezes: 2^10 mod 1000
    r = modp(10, 1000)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c16_r1():
    # [R1/normal] Módulo primo pequeno com expoente médio: 2^5 mod 7
    r = modp(5, 7)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c17_r1():
    # [R1/normal] Módulo composto: 2^8 mod 10
    r = modp(8, 10)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c18_r1():
    # [R1/normal] Expoente par com módulo ímpar: 2^6 mod 9
    r = modp(6, 9)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] Passagem dos argumentos por palavra-chave
    r = modp(n=3, p=5)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/invalida] Expoente negativo: fora do domínio dos inteiros não negativos
    r = modp(-1, 5)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/invalida] Módulo negativo: fora do domínio descrito
    r = modp(3, -5)
    assert type(r).__name__ == 'int'
    assert r == -2
