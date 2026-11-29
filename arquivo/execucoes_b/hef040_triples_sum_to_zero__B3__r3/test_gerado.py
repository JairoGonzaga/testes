"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo da docstring sem trio que soma zero (sem negativos)
    r = triples_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Trio distinto [1, 3, -2] soma zero, com elemento repetido presente
    r = triples_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos sem trio que soma zero
    r = triples_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Trio [2, -5, 3] soma zero dentro de lista maior
    r = triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento (menos de três elementos)
    r = triples_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia (menos de três elementos)
    r = triples_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos, que somam zero mas não formam trio
    r = triples_sum_to_zero([3, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos que somam zero
    r = triples_sum_to_zero([1, 2, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos que não somam zero
    r = triples_sum_to_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Três elementos iguais a zero: os elementos são distintos por posição, soma zero
    r = triples_sum_to_zero([0, 0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Trio que soma zero aparece apenas no fim da lista
    r = triples_sum_to_zero([5, 6, 7, -1, -2, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Zero como um dos três elementos, sem outro par que anule (sem trio)
    r = triples_sum_to_zero([0, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Zero como um dos três elementos, com par que anula (trio existe)
    r = triples_sum_to_zero([0, 4, -4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Todos os elementos negativos, sem trio que soma zero
    r = triples_sum_to_zero([-1, -2, -3, -4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Lista com negativos e positivos onde nenhum trio soma zero
    r = triples_sum_to_zero([-5, 1, 2, 8])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Trio que soma zero com negativos no início e positivos no fim
    r = triples_sum_to_zero([-4, -1, 5, 0, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/normal] Lista de dois pares iguais somando zero, sem trio distinto de soma zero
    r = triples_sum_to_zero([2, 2, -2, -2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Lista de quatro elementos onde o trio [1, 2, -3] existe
    r = triples_sum_to_zero([1, 2, 4, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Lista com valores repetidos sem trio de soma zero
    r = triples_sum_to_zero([1, 1, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Lista onde o único trio que soma zero envolve o maior negativo
    r = triples_sum_to_zero([10, -10, 20, 30, -20])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Lista com grande quantidade de zeros e um trio de números que somam zero
    r = triples_sum_to_zero([0, 0, 1, -1, 0])
    assert type(r).__name__ == 'bool'
    assert r == True
