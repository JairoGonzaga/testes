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
    # [R1/normal] lista crescente com elementos repetidos (não estritamente crescente, mas monotônica não-decrescente)
    r = monotonic([1, 1, 2, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] lista decrescente com elementos repetidos
    r = monotonic([3, 3, 2, 1, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] lista com todos os elementos iguais
    r = monotonic([7, 7, 7, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] lista que cresce e depois decresce (pico no meio)
    r = monotonic([1, 3, 5, 4, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] lista que decresce e depois cresce (vale no meio)
    r = monotonic([5, 3, 1, 2, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] lista crescente com números negativos
    r = monotonic([-10, -5, -1, 0, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] lista não monotônica apenas no último par
    r = monotonic([1, 2, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] lista não monotônica apenas no primeiro par
    r = monotonic([2, 1, 3, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] queda mínima (diferença 1) após sequência crescente quebra a monotonicidade
    r = monotonic([1, 2, 3, 3, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] lista com repetição nas bordas, ainda monotônica não-crescente
    r = monotonic([5, 5, 4, 4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] lista com valores de ponto flutuante crescentes
    r = monotonic([0.1, 0.2, 0.3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/fronteira] lista com valores de ponto flutuante não monotônica por pequena diferença
    r = monotonic([0.1, 0.3, 0.2])
    assert type(r).__name__ == 'bool'
    assert r == False
