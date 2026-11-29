"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: sem trio que some zero
    r = triples_sum_to_zero([1, 3, 5, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: trio 1+1-2 com elementos repetidos em valor mas distintos em posição, resultado True
    r = triples_sum_to_zero([1, 3, -2, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhum trio soma zero
    r = triples_sum_to_zero([1, 2, 3, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: trio 2+3-5 presente entre outros valores
    r = triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/invalida] Lista com um único elemento não forma trio, resultado False
    r = triples_sum_to_zero([1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui três elementos, resultado False
    r = triples_sum_to_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos não forma trio, resultado False
    r = triples_sum_to_zero([0, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos somando zero, menor caso positivo
    r = triples_sum_to_zero([1, 2, -3])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos que não somam zero
    r = triples_sum_to_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Três zeros: soma zero com elementos distintos em posição
    r = triples_sum_to_zero([0, 0, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/fronteira] Dois zeros e um não-zero: soma não é zero
    r = triples_sum_to_zero([0, 0, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Trio que soma zero com números negativos apenas (soma negativa, não zero)
    r = triples_sum_to_zero([-1, -2, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Trio com todos positivos, soma nunca zero, mesmo com pares que se anulam
    r = triples_sum_to_zero([1, 1, 2, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Soma zero exige os três elementos: dois elementos que se anulam não bastam
    r = triples_sum_to_zero([4, -4, 7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Trio que soma zero aparece no final da lista
    r = triples_sum_to_zero([9, 8, 7, 6, 5, -11])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Trio que soma zero aparece no início da lista
    r = triples_sum_to_zero([-3, 1, 2, 10, 20])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Lista com elementos repetidos onde só um valor se repete, sem trio válido
    r = triples_sum_to_zero([5, 5, 5, 5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Lista maior sem nenhum trio que some zero
    r = triples_sum_to_zero([10, 20, 30, 40, 50, 60])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Trio com soma zero envolvendo valor negativo maior em módulo que os outros
    r = triples_sum_to_zero([-10, 4, 6, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Lista com quatro elementos onde o único trio possível não soma zero
    r = triples_sum_to_zero([1, 2, 4, -6])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Duas combinações distintas de trios, uma delas soma zero
    r = triples_sum_to_zero([3, -3, 0, 8, 2])
    assert type(r).__name__ == 'bool'
    assert r == True
