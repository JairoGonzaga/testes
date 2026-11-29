"""Testes gerados pela condição B (agente) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True (exemplo da docstring)
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista com elementos que sobem e descem não é monotônica (exemplo da docstring)
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True (exemplo da docstring)
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/fronteira] Lista vazia é trivialmente monotônica
    assert monotonic([]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento é trivialmente monotônica
    assert monotonic([5]) == True


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos distintos crescentes é monotônica
    assert monotonic([1, 2]) == True


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos distintos decrescentes é monotônica
    assert monotonic([2, 1]) == True


def test_c8_r1():
    # [R1/fronteira] Lista com todos os elementos iguais é monotônica (crescente e decrescente ao mesmo tempo)
    assert monotonic([3, 3, 3, 3]) == True


def test_c9_r1():
    # [R1/fronteira] Lista não-decrescente com repetições consecutivas em sequência crescente é monotônica
    assert monotonic([1, 2, 2, 3]) == True


def test_c10_r1():
    # [R1/fronteira] Lista não-crescente com repetições consecutivas em sequência decrescente é monotônica
    assert monotonic([3, 2, 2, 1]) == True


def test_c11_r1():
    # [R1/fronteira] Lista com subida seguida de repetição e depois descida não é monotônica
    assert monotonic([1, 2, 2, 1]) == False


def test_c12_r1():
    # [R1/fronteira] Lista que desce e depois sobe não é monotônica no caso mínimo
    assert monotonic([1, 0, 1]) == False


def test_c13_r1():
    # [R1/fronteira] Lista de três elementos com pico no meio não é monotônica
    assert monotonic([1, 3, 2]) == False


def test_c14_r1():
    # [R1/normal] Lista de inteiros negativos crescente é monotônica
    assert monotonic([-10, -5, 0, 7]) == True


def test_c15_r1():
    # [R1/normal] Lista de números de ponto flutuante crescente é monotônica
    assert monotonic([0.1, 0.5, 2.75]) == True


def test_c16_r1():
    # [R1/normal] Lista de números de ponto flutuante fora de ordem não é monotônica
    assert monotonic([0.1, 0.5, 0.2]) == False


def test_c17_r1():
    # [R1/fronteira] Lista crescente com valores muito grandes é monotônica
    assert monotonic([10**30, 10**31]) == True


def test_c18_r1():
    # [R1/fronteira] Lista decrescente que inclui infinito negativo é monotônica
    assert monotonic([float('inf'), 0, -float('inf')]) == True
