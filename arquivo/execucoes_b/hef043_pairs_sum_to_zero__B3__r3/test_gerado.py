"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista de exemplo da docstring sem pares somando zero (sem negativos correspondentes)
    r = pairs_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista com elementos repetidos (1 e 1) que não somam zero
    r = pairs_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista somente com positivos crescentes, sem pares que somem zero
    r = pairs_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Lista com par 2 e -2 que soma zero no meio da lista
    r = pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Par simples de opostos positivo e negativo
    r = pairs_sum_to_zero([3, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] Par de opostos com o negativo antes do positivo
    r = pairs_sum_to_zero([-7, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Par de opostos no início e no fim de lista maior
    r = pairs_sum_to_zero([4, 1, 2, 9, -4])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Apenas negativos, nenhum par soma zero
    r = pairs_sum_to_zero([-1, -2, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Vários pares de opostos presentes simultaneamente
    r = pairs_sum_to_zero([1, -1, 2, -2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Lista com negativos e positivos sem soma zero entre elementos distintos
    r = pairs_sum_to_zero([-3, 1, 5, -2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Lista com um único elemento zero (não há dois elementos distintos)
    r = pairs_sum_to_zero([0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Lista com um único elemento não nulo
    r = pairs_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] Lista vazia, sem dois elementos distintos
    r = pairs_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Lista com dois zeros: soma zero entre elementos distintos (posições diferentes)
    r = pairs_sum_to_zero([0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos que somam zero no limite mínimo de tamanho
    r = pairs_sum_to_zero([5, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Lista com dois elementos que não somam zero (1 e 2)
    r = pairs_sum_to_zero([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Par de opostos com valor 1 e -1, limite próximo de zero
    r = pairs_sum_to_zero([1, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Valor 0 presente junto com outro elemento não nulo, sem par oposto
    r = pairs_sum_to_zero([0, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] Par com valor próximo do par anterior, mas soma 1 (não zero)
    r = pairs_sum_to_zero([2, -1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/fronteira] Lista com par de opostos apenas nas duas últimas posições
    r = pairs_sum_to_zero([9, 8, 7, -6, 6])
    assert type(r).__name__ == 'bool'
    assert r == True
