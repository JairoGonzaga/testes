"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo sem par que some zero (contém 0 mas sem par complementar)
    r = pairs_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista com elementos repetidos e negativo, sem par distinto somando zero
    r = pairs_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista somente positiva sem nenhum par somando zero
    r = pairs_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Lista do exemplo com par distinto (2 e -2 não existem; -5 e 5) somando zero
    r = pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento: não há dois elementos distintos
    r = pairs_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia: não há dois elementos distintos
    r = pairs_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Dois elementos que somam zero (menor caso positivo possível)
    r = pairs_sum_to_zero([1, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Dois elementos que não somam zero (quase par: soma 1)
    r = pairs_sum_to_zero([1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Par que soma quase zero mas não zero (soma 1 com -2)
    r = pairs_sum_to_zero([1, -2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Um zero isolado não forma par distinto
    r = pairs_sum_to_zero([0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Dois zeros: são dois elementos distintos (posições) que somam zero
    r = pairs_sum_to_zero([0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Zero com outro elemento positivo, sem par zero
    r = pairs_sum_to_zero([0, 4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Par que soma zero aparece no fim da lista
    r = pairs_sum_to_zero([9, 8, 7, -7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Par que soma zero aparece no início da lista
    r = pairs_sum_to_zero([-3, 8, 7, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Todos os elementos negativos, sem par que some zero
    r = pairs_sum_to_zero([-1, -2, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Múltiplos pares que somam zero
    r = pairs_sum_to_zero([1, -1, 2, -2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Valor único repetido sem complemento (soma 2x nunca zero para positivos)
    r = pairs_sum_to_zero([5, 5, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Par que soma zero com inteiro negativo e positivo maiores
    r = pairs_sum_to_zero([10, -10, 3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Lista com par que soma zero no meio e elementos não relacionados nas extremidades
    r = pairs_sum_to_zero([4, 6, -6, 9])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/fronteira] Lista de dois elementos iguais não nulos (soma diferente de zero)
    r = pairs_sum_to_zero([3, 3])
    assert type(r).__name__ == 'bool'
    assert r == False
