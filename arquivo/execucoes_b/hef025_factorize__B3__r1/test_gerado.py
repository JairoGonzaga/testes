"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef025_factorize."""

import math

import pytest

from alvo import factorize


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 8 = 2*2*2 com fator repetido por multiplicidade
    r = factorize(8)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2]


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 25 = 5*5, fator primo repetido
    r = factorize(25)
    assert type(r).__name__ == 'list'
    assert r == [5, 5]


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 70 = 2*5*7, fatores distintos em ordem crescente
    r = factorize(70)
    assert type(r).__name__ == 'list'
    assert r == [2, 5, 7]


def test_c4_r1():
    # [R1/normal] Número primo pequeno: fatoração é o próprio número
    r = factorize(7)
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c5_r1():
    # [R1/normal] Potência de 2 com expoente maior que 1
    r = factorize(16)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 2]


def test_c6_r1():
    # [R1/normal] Fatores primos com multiplicidades mistas e ordem crescente
    r = factorize(12)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 3]


def test_c7_r1():
    # [R1/normal] Número com vários fatores repetidos de primos diferentes
    r = factorize(360)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3, 3, 5]


def test_c8_r1():
    # [R1/normal] Produto de dois primos distintos, verifica ordem crescente
    r = factorize(15)
    assert type(r).__name__ == 'list'
    assert r == [3, 5]


def test_c9_r1():
    # [R1/normal] Potência de 3 com expoente 3
    r = factorize(27)
    assert type(r).__name__ == 'list'
    assert r == [3, 3, 3]


def test_c10_r1():
    # [R1/fronteira] Menor número composto possível (2*2), limite inferior da fatoração não trivial
    r = factorize(4)
    assert type(r).__name__ == 'list'
    assert r == [2, 2]


def test_c11_r1():
    # [R1/fronteira] Menor primo ímpar, fronteira entre primos pequenos
    r = factorize(3)
    assert type(r).__name__ == 'list'
    assert r == [3]


def test_c12_r1():
    # [R1/fronteira] Entrada 2, menor primo: lista com um único elemento
    r = factorize(2)
    assert type(r).__name__ == 'list'
    assert r == [2]


def test_c13_r1():
    # [R1/fronteira] Entrada 1, limite do domínio: produto vazio de fatores
    r = factorize(1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Quadrado de primo logo acima do limite de 2 para 4 e 9
    r = factorize(9)
    assert type(r).__name__ == 'list'
    assert r == [3, 3]


def test_c15_r1():
    # [R1/fronteira] Número com fator primo grande no fim da lista (ordem crescente)
    r = factorize(46)
    assert type(r).__name__ == 'list'
    assert r == [2, 23]


def test_c16_r1():
    # [R1/normal] Número com muitas repetições de 2 seguido de primo maior
    r = factorize(40)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 5]


def test_c17_r1():
    # [R1/normal] Primo de dois dígitos, fatoração trivial
    r = factorize(97)
    assert type(r).__name__ == 'list'
    assert r == [97]


def test_c18_r1():
    # [R1/normal] Número com fator 5 repetido e fator 2 repetido
    r = factorize(100)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 5, 5]


def test_c19_r1():
    # [R1/normal] Produto de três primos distintos em ordem
    r = factorize(105)
    assert type(r).__name__ == 'list'
    assert r == [3, 5, 7]


def test_c20_r1():
    # [R1/normal] Número moderado com fatores repetidos de 3 e 2
    r = factorize(72)
    assert type(r).__name__ == 'list'
    assert r == [2, 2, 2, 3, 3]


def test_c21_r1():
    # [R1/normal] Número com fator 7 repetido e fator menor
    r = factorize(98)
    assert type(r).__name__ == 'list'
    assert r == [2, 7, 7]


def test_c22_r1():
    # [R1/fronteira] Logo abaixo de potência de 2 para verificar multiplicidade exata
    r = factorize(31)
    assert type(r).__name__ == 'list'
    assert r == [31]


def test_c23_r1():
    # [R1/fronteira] Logo acima de potência de 2 para verificar multiplicidade exata
    r = factorize(33)
    assert type(r).__name__ == 'list'
    assert r == [3, 11]
