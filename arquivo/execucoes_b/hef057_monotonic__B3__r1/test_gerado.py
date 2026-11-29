"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente (exemplo da docstring)
    r = monotonic([1, 2, 4, 20])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Lista com subida e descida (não monotônica)
    r = monotonic([1, 20, 4, 10])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente (exemplo da docstring)
    r = monotonic([4, 1, 0, -10])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Lista crescente com valores negativos
    r = monotonic([-5, -3, -1, 0, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Lista decrescente com valores negativos
    r = monotonic([2, 0, -1, -3, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Lista não monotônica com valores negativos
    r = monotonic([-5, 3, -4, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Lista crescente com um único pico no meio
    r = monotonic([1, 2, 9, 3, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Lista não monotônica com um vale no meio
    r = monotonic([5, 3, 1, 4, 6])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Lista de strings crescente em ordem lexicográfica
    r = monotonic(['a', 'b', 'c'])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Lista de strings não monotônica
    r = monotonic(['b', 'a', 'c'])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Lista de floats crescente
    r = monotonic([0.1, 0.5, 1.5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Lista de floats não monotônica
    r = monotonic([0.1, 1.5, 0.5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Lista vazia
    r = monotonic([])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento
    r = monotonic([7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos crescentes (menor caso não trivial crescente)
    r = monotonic([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos decrescentes
    r = monotonic([2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Lista com dois elementos iguais (fronteira entre crescente e decrescente)
    r = monotonic([3, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Lista com todos os elementos iguais
    r = monotonic([4, 4, 4, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] Lista crescente com dois elementos iguais consecutivos no meio
    r = monotonic([1, 2, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Lista quase crescente: última posição quebra a ordem
    r = monotonic([1, 2, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/fronteira] Lista quase decrescente: última posição quebra a ordem
    r = monotonic([3, 2, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/fronteira] Lista crescente com primeiro e segundo elementos iguais
    r = monotonic([1, 1, 2, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c23_r1():
    # [R1/invalida] Entrada que não é lista (tupla) — regras não definem o resultado; registrar apenas o comportamento observado sem asserção de valor
    r = monotonic((1, 2, 3))
    assert type(r).__name__ == 'bool'
    assert r == True
