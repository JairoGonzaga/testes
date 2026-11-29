"""Testes gerados pela condição B2 (agente v2) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True (exemplo da docstring)
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista com subida e descida sem ordem monotônica retorna False (exemplo da docstring)
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True (exemplo da docstring)
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/normal] Lista crescente com números negativos retorna True
    assert monotonic([-10, -5, -1, 0, 3]) == True


def test_c5_r1():
    # [R1/normal] Lista decrescente com números negativos retorna True
    assert monotonic([-1, -5, -10, -20]) == True


def test_c6_r1():
    # [R1/normal] Lista crescente com valores reais retorna True
    assert monotonic([0.1, 0.5, 1.25, 3.75]) == True


def test_c7_r1():
    # [R1/normal] Lista decrescente com valores reais retorna True
    assert monotonic([3.75, 1.25, 0.5, 0.1]) == True


def test_c8_r1():
    # [R1/normal] Lista com apenas um mini-padrão de descida no meio (crescente, depois decrescente) retorna False
    assert monotonic([1, 3, 5, 4]) == False


def test_c9_r1():
    # [R1/normal] Lista com descida seguida de subida retorna False
    assert monotonic([5, 3, 4, 6]) == False


def test_c10_r1():
    # [R1/normal] Lista em que apenas o último elemento quebra a ordem crescente retorna False
    assert monotonic([1, 2, 3, 4, 2]) == False


def test_c11_r1():
    # [R1/normal] Lista em que apenas o último elemento quebra a ordem decrescente retorna False
    assert monotonic([5, 4, 3, 2, 4]) == False


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento é trivialmente monotônica e retorna True
    assert monotonic([7]) == True


def test_c13_r1():
    # [R1/fronteira] Lista de dois elementos crescentes retorna True (menor caso não trivial crescente)
    assert monotonic([1, 2]) == True


def test_c14_r1():
    # [R1/fronteira] Lista de dois elementos decrescentes retorna True
    assert monotonic([2, 1]) == True


def test_c15_r1():
    # [R1/fronteira] Lista vazia é trivialmente monotônica e retorna True
    assert monotonic([]) == True


def test_c16_r1():
    # [R1/fronteira] Lista com elementos iguais (não estritamente monotônica, mas não-decrescente e não-crescente) retorna True
    assert monotonic([3, 3, 3, 3]) == True


def test_c17_r1():
    # [R1/fronteira] Lista com repetições no crescimento (não-decrescente) retorna True
    assert monotonic([1, 1, 2, 2, 5]) == True


def test_c18_r1():
    # [R1/fronteira] Lista com repetições no decrescimento (não-crescente) retorna True
    assert monotonic([9, 9, 4, 4, 0]) == True


def test_c19_r1():
    # [R1/fronteira] Lista com repetições seguidas de quebra de ordem retorna False
    assert monotonic([1, 1, 2, 1]) == False


def test_c20_r1():
    # [R1/normal] Lista de dois elementos iguais é monotônica e retorna True
    assert monotonic([5, 5]) == True


def test_c21_r1():
    # [R1/normal] Lista longa estritamente crescente retorna True
    assert monotonic([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == True


def test_c22_r1():
    # [R1/normal] Lista longa com uma única quebra no meio retorna False
    assert monotonic([1, 2, 3, 4, 10, 6, 7, 8, 9]) == False


def test_c23_r1():
    # [R1/normal] Lista com ordem crescente após valores grandes retorna True (inteiros muito grandes)
    assert monotonic([10**20, 10**21, 10**30]) == True
