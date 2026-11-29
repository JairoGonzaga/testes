"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef005_intersperse."""

import math

import pytest

from alvo import intersperse


def test_c1_r1():
    # [R1/normal] Lista vazia retorna lista vazia (sem delimitadores a inserir)
    r = intersperse([], 4)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: três elementos com delimitador 4
    r = intersperse([1, 2, 3], 4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 4, 3]


def test_c3_r1():
    # [R1/fronteira] Lista com um único elemento: nenhum delimitador deve ser inserido
    r = intersperse([7], 0)
    assert type(r).__name__ == 'list'
    assert r == [7]


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos: exatamente um delimitador entre eles
    r = intersperse([1, 2], 9)
    assert type(r).__name__ == 'list'
    assert r == [1, 9, 2]


def test_c5_r1():
    # [R1/normal] Quatro elementos com delimitador negativo
    r = intersperse([5, 6, 7, 8], -1)
    assert type(r).__name__ == 'list'
    assert r == [5, -1, 6, -1, 7, -1, 8]


def test_c6_r1():
    # [R1/normal] Delimitador zero entre elementos positivos
    r = intersperse([1, 2, 3], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3]


def test_c7_r1():
    # [R1/normal] Elementos repetidos iguais ao delimitador
    r = intersperse([4, 4, 4], 4)
    assert type(r).__name__ == 'list'
    assert r == [4, 4, 4, 4, 4]


def test_c8_r1():
    # [R1/normal] Elementos repetidos diferentes do delimitador
    r = intersperse([2, 2, 2], 3)
    assert type(r).__name__ == 'list'
    assert r == [2, 3, 2, 3, 2]


def test_c9_r1():
    # [R1/normal] Lista com elementos negativos e delimitador positivo
    r = intersperse([-1, -2, -3], 10)
    assert type(r).__name__ == 'list'
    assert r == [-1, 10, -2, 10, -3]


def test_c10_r1():
    # [R1/normal] Lista de cinco elementos crescentes
    r = intersperse([1, 2, 3, 4, 5], 0)
    assert type(r).__name__ == 'list'
    assert r == [1, 0, 2, 0, 3, 0, 4, 0, 5]


def test_c11_r1():
    # [R1/normal] Lista de tamanho par com delimitador negativo
    r = intersperse([10, 20, 30, 40], -5)
    assert type(r).__name__ == 'list'
    assert r == [10, -5, 20, -5, 30, -5, 40]


def test_c12_r1():
    # [R1/normal] Lista de tamanho ímpar com delimitador positivo
    r = intersperse([10, 20, 30, 40, 50], 1)
    assert type(r).__name__ == 'list'
    assert r == [10, 1, 20, 1, 30, 1, 40, 1, 50]


def test_c13_r1():
    # [R1/normal] Passagem do delimitador por keyword argument
    r = intersperse([1, 2, 3], delimeter=4)
    assert type(r).__name__ == 'list'
    assert r == [1, 4, 2, 4, 3]


def test_c14_r1():
    # [R1/normal] Passagem da lista por keyword argument em lista vazia
    r = intersperse(numbers=[], delimeter=4)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c15_r1():
    # [R1/fronteira] Lista com um único elemento negativo
    r = intersperse([-3], 2)
    assert type(r).__name__ == 'list'
    assert r == [-3]


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos iguais e delimitador igual a eles
    r = intersperse([0, 0], 0)
    assert type(r).__name__ == 'list'
    assert r == [0, 0, 0]


def test_c17_r1():
    # [R1/normal] Mistura de positivos e negativos com delimitador negativo
    r = intersperse([3, -3, 3, -3], -9)
    assert type(r).__name__ == 'list'
    assert r == [3, -9, -3, -9, 3, -9, -3]


def test_c18_r1():
    # [R1/normal] Lista de seis elementos com delimitador 100
    r = intersperse([1, 2, 3, 4, 5, 6], 100)
    assert type(r).__name__ == 'list'
    assert r == [1, 100, 2, 100, 3, 100, 4, 100, 5, 100, 6]


def test_c19_r1():
    # [R1/normal] Valores grandes nos elementos e delimitador pequeno
    r = intersperse([1000, 2000, 3000], 1)
    assert type(r).__name__ == 'list'
    assert r == [1000, 1, 2000, 1, 3000]


def test_c20_r1():
    # [R1/normal] Lista de dois elementos com delimitador zero
    r = intersperse([8, 9], 0)
    assert type(r).__name__ == 'list'
    assert r == [8, 0, 9]


def test_c21_r1():
    # [R1/fronteira] Lista vazia com delimitador negativo
    r = intersperse([], -2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c22_r1():
    # [R1/normal] Três elementos onde o delimitador coincide com o primeiro elemento
    r = intersperse([5, 1, 2], 5)
    assert type(r).__name__ == 'list'
    assert r == [5, 5, 1, 5, 2]


def test_c23_r1():
    # [R1/normal] Três elementos onde o delimitador coincide com o último elemento
    r = intersperse([1, 2, 5], 5)
    assert type(r).__name__ == 'list'
    assert r == [1, 5, 2, 5, 5]


def test_c24_r1():
    # [R1/normal] Lista de sete elementos pequenos com delimitador 7
    r = intersperse([1, 2, 3, 4, 5, 6, 7], 7)
    assert type(r).__name__ == 'list'
    assert r == [1, 7, 2, 7, 3, 7, 4, 7, 5, 7, 6, 7, 7]
