"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] lista estritamente crescente (exemplo da docstring)
    r = monotonic([1, 2, 4, 20])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] lista não monotônica (sobe e desce)
    r = monotonic([1, 20, 4, 10])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] lista estritamente decrescente (exemplo da docstring)
    r = monotonic([4, 1, 0, -10])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] lista vazia é trivialmente monotônica
    r = monotonic([])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] lista com um único elemento
    r = monotonic([5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] lista com dois elementos crescentes
    r = monotonic([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] lista com dois elementos decrescentes
    r = monotonic([2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] lista não monotônica com dois elementos iguais no meio
    r = monotonic([1, 3, 2, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] lista não decrescente com valores repetidos (crescente com igualdades)
    r = monotonic([1, 2, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] lista não crescente com valores repetidos (decrescente com igualdades)
    r = monotonic([3, 2, 2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] lista com todos os elementos iguais
    r = monotonic([7, 7, 7, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] lista crescente com um único passo que quebra monotonia no final
    r = monotonic([1, 2, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] lista decrescente com um único passo que quebra monotonia no início
    r = monotonic([1, 3, 2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] lista de dois elementos iguais (crescente e decrescente simultaneamente)
    r = monotonic([4, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] lista com números negativos crescente
    r = monotonic([-5, -3, -1, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] lista com números negativos decrescente
    r = monotonic([0, -1, -3, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] lista com zeros e valores mistos sem monotonia
    r = monotonic([0, -2, 3, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] lista de floats crescente
    r = monotonic([0.5, 1.5, 2.25])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] lista de floats não monotônica
    r = monotonic([0.5, 2.0, 1.0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] lista longa crescente de inteiros pequenos
    r = monotonic([1, 2, 3, 4, 5, 6, 7, 8])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] lista longa com uma única quebra no meio
    r = monotonic([1, 2, 3, 9, 4, 5, 6])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] lista de strings crescente em ordem lexicográfica
    r = monotonic(['a', 'b', 'c'])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/normal] lista de strings não monotônica
    r = monotonic(['b', 'a', 'c'])
    assert type(r).__name__ == 'bool'
    assert r == False
