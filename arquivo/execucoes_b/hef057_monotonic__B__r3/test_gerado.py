"""Testes gerados pela condição B (agente) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista não monotônica (sobe e desce) retorna False
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/fronteira] Lista vazia é trivialmente monotônica
    assert monotonic([]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento é monotônica
    assert monotonic([7]) == True


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos crescentes é monotônica
    assert monotonic([1, 2]) == True


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos decrescentes é monotônica
    assert monotonic([2, 1]) == True


def test_c8_r1():
    # [R1/fronteira] Lista com elementos repetidos e não decrescentes é monotônica (não estritamente crescente)
    assert monotonic([1, 1, 2, 2, 3]) == True


def test_c9_r1():
    # [R1/fronteira] Lista com todos os elementos iguais é monotônica
    assert monotonic([5, 5, 5, 5]) == True


def test_c10_r1():
    # [R1/fronteira] Lista com elementos repetidos e não monotônica retorna False
    assert monotonic([1, 2, 2, 1, 3]) == False


def test_c11_r1():
    # [R1/fronteira] Queda mínima no último par invalida a monotonicidade
    assert monotonic([1, 2, 3, 2]) == False


def test_c12_r1():
    # [R1/fronteira] Subida mínima no último par invalida a monotonicidade decrescente
    assert monotonic([3, 2, 1, 2]) == False


def test_c13_r1():
    # [R1/normal] Lista com números negativos crescente retorna True
    assert monotonic([-10, -5, 0, 3]) == True


def test_c14_r1():
    # [R1/normal] Lista com números de ponto flutuante decrescente retorna True
    assert monotonic([3.5, 2.0, 2.0, -1.25]) == True


def test_c15_r1():
    # [R1/normal] Lista com inteiros grandes crescente retorna True
    assert monotonic([10**20, 10**21, 10**30]) == True
