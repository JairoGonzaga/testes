"""Testes gerados pela condição B (agente) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True (exemplo da docstring)
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista com elementos que sobem e descem não é monotônica, retorna False (exemplo da docstring)
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True (exemplo da docstring)
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/fronteira] Lista vazia é trivialmente monotônica
    assert monotonic([]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento é trivialmente monotônica
    assert monotonic([7]) == True


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos crescentes é monotônica
    assert monotonic([1, 2]) == True


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos decrescentes é monotônica
    assert monotonic([2, 1]) == True


def test_c8_r1():
    # [R1/fronteira] Elementos iguais consecutivos (não decrescente) são monotonicamente crescentes
    assert monotonic([1, 1, 1]) == True


def test_c9_r1():
    # [R1/fronteira] Lista com todos os elementos iguais é monotônica
    assert monotonic([5, 5, 5, 5]) == True


def test_c10_r1():
    # [R1/fronteira] Crescente com repetições no meio é monotônica
    assert monotonic([1, 2, 2, 3]) == True


def test_c11_r1():
    # [R1/fronteira] Decrescente com repetições no meio é monotônica
    assert monotonic([3, 2, 2, 1]) == True


def test_c12_r1():
    # [R1/fronteira] Uma única quebra no final torna a lista não monotônica
    assert monotonic([1, 2, 3, 2]) == False


def test_c13_r1():
    # [R1/fronteira] Uma única quebra no início torna a lista não monotônica
    assert monotonic([2, 1, 2, 3]) == False


def test_c14_r1():
    # [R1/normal] Lista com números negativos estritamente crescente é monotônica
    assert monotonic([-10, -5, 0, 5]) == True


def test_c15_r1():
    # [R1/normal] Lista com números de ponto flutuante crescente é monotônica
    assert monotonic([0.1, 0.5, 2.25]) == True


def test_c16_r1():
    # [R1/normal] Lista de ponto flutuante que oscila não é monotônica
    assert monotonic([0.1, 0.5, 0.2]) == False
