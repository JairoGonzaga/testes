"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2, fatores repetidos conforme multiplicidade
    r = factorize(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5
    r = factorize(25)
    assert type(r).__name__ == 'list'
    assert r == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, ordem crescente
    r = factorize(70)
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 7]


def test_c4_r1():
    # [R1/fronteira] Menor primo: 2 é primo e fatora-se em si mesmo
    r = factorize(2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c5_r1():
    # [R1/fronteira] 3 é primo, fatoração trivial
    r = factorize(3)
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c6_r1():
    # [R1/normal] Primo maior que 2 sem repetição
    r = factorize(13)
    assert type(r).__name__ == 'list'
    assert r == [13]


def test_c7_r1():
    # [R1/normal] Potência de 2 com expoente maior: 16 = 2^4
    r = factorize(16)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2]


def test_c8_r1():
    # [R1/normal] Potência de primo ímpar: 27 = 3^3
    r = factorize(27)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c9_r1():
    # [R1/normal] Número com primos repetidos e não repetidos: 12 = 2*2*3
    r = factorize(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 3]


def test_c10_r1():
    # [R1/normal] Fatores ordenados mesmo quando o maior primo aparece antes na decomposição: 45 = 3*3*5
    r = factorize(45)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 5]


def test_c11_r1():
    # [R1/normal] Produto de três primos distintos: 30 = 2*3*5
    r = factorize(30)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 5]


def test_c12_r1():
    # [R1/normal] Quadrado de primo maior: 49 = 7*7
    r = factorize(49)
    assert type(r).__name__ == 'list'
    assert r == [7, 7]


def test_c13_r1():
    # [R1/normal] Produto dos fatores deve igualar a entrada: 360 = 2^3*3^2*5
    r = factorize(360)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3, 3, 5]


def test_c14_r1():
    # [R1/normal] Número com multiplicidade mista: 100 = 2*2*5*5
    r = factorize(100)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 5, 5]


def test_c15_r1():
    # [R1/normal] Número grande com fatores pequenos: 1024 = 2^10
    r = factorize(1024)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]


def test_c16_r1():
    # [R1/normal] Primo de dois dígitos: 97
    r = factorize(97)
    assert type(r).__name__ == 'list'
    assert r == [97]


def test_c17_r1():
    # [R1/normal] Fatores de um número composto com primo grande: 221 = 13*17
    r = factorize(221)
    assert type(r).__name__ == 'list'
    assert r == [13, 17]


def test_c18_r1():
    # [R1/normal] Número com 4 fatores ordenados: 84 = 2*2*3*7
    r = factorize(84)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 3, 7]


def test_c19_r1():
    # [R1/fronteira] Entrada 4, menor composto com repetição
    r = factorize(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c20_r1():
    # [R1/fronteira] Entrada 6, menor composto com dois primos distintos
    r = factorize(6)
    assert type(r).__name__ == 'list'
    assert r == [2, 3]


def test_c21_r1():
    # [R1/normal] Número com fator primo repetido em blocos: 72 = 2^3*3^2
    r = factorize(72)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3, 3]


def test_c22_r1():
    # [R1/normal] Número ímpar composto: 91 = 7*13
    r = factorize(91)
    assert type(r).__name__ == 'list'
    assert r == [7, 13]


def test_c23_r1():
    # [R1/normal] Quadrado de composto que contém primos repetidos: 36 = 2*2*3*3
    r = factorize(36)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 3, 3]
