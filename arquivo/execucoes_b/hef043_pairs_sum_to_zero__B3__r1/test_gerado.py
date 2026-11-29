"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista do exemplo sem pares que somam zero (inclui zero isolado)
    r = pairs_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Lista com negativo e positivo iguais, mas sem par distinto que some zero (1+1 não conta: elementos devem ser distintos em posição)
    r = pairs_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Lista somente positiva, sem pares que somem zero
    r = pairs_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Lista com par 2 e -2... par (-5, 5) que soma zero entre outros elementos
    r = pairs_sum_to_zero([2, 4, -5, 3, 5, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento (sem par possível)
    r = pairs_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia (nenhum par de elementos distintos)
    r = pairs_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos que somam zero (menor caso positivo)
    r = pairs_sum_to_zero([3, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Lista com dois elementos que quase somam zero (soma 1)
    r = pairs_sum_to_zero([3, -2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Lista com dois elementos que somam zero um pouco além do limite (soma -1)
    r = pairs_sum_to_zero([3, -4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Dois zeros: elementos distintos em posição que somam zero
    r = pairs_sum_to_zero([0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Zero isolado com outros positivos: não há par distinto somando zero
    r = pairs_sum_to_zero([0, 4, 6])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Par que soma zero aparece no fim da lista
    r = pairs_sum_to_zero([9, 8, 7, -7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Par que soma zero aparece no início da lista
    r = pairs_sum_to_zero([-7, 9, 8, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Somente negativos, sem par que some zero
    r = pairs_sum_to_zero([-1, -2, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Vários pares que somam zero na mesma lista
    r = pairs_sum_to_zero([1, -1, 2, -2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Números repetidos sem par distinto que some zero
    r = pairs_sum_to_zero([5, 5, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Par que soma zero formado por valores grandes porém pequenos o suficiente
    r = pairs_sum_to_zero([1000, 2, -1000])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/invalida] Elementos não inteiros (strings); regras só definem listas de inteiros
    r = pairs_sum_to_zero(['a', 'b'])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Lista longa de valores em que o par que soma zero está no meio
    r = pairs_sum_to_zero([10, 20, 30, 4, -4, 50, 60])
    assert type(r).__name__ == 'bool'
    assert r == True
