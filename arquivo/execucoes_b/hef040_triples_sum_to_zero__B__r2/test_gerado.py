"""Testes gerados pela condição B (agente) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista sem nenhum trio de elementos distintos que some zero (todos positivos ou soma nunca zero) retorna False
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista com trio distinto cuja soma é zero (1 + 3 + (-2) = 2 não; 1 + (-2) + 1 usa elementos repetidos) — caso da docstring com trio válido retorna True
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos sem trio de soma zero retorna False
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista maior contendo trio distinto de soma zero (2 + 3 + (-5)) retorna True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento não possui três elementos distintos e retorna False
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui três elementos distintos e retorna False
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos não possui três elementos distintos e retorna False
    assert triples_sum_to_zero([0, 0]) == False


def test_c8_r1():
    # [R1/fronteira] Lista com exatamente três elementos distintos cuja soma é zero retorna True
    assert triples_sum_to_zero([-1, 0, 1]) == True


def test_c9_r1():
    # [R1/fronteira] Lista com exatamente três elementos distintos cuja soma não é zero retorna False
    assert triples_sum_to_zero([1, 2, 3]) == False


def test_c10_r1():
    # [R1/fronteira] Três zeros são elementos repetidos em posições diferentes; a regra exige elementos distintos, mas a especificação fala em elementos distintos da lista — o caso [0,0,0] com três entradas de valor zero
    assert triples_sum_to_zero([0, 0, 0]) == False


def test_c11_r1():
    # [R1/normal] Trio de soma zero formado apenas por negativos e positivos em ordem não ordenada (5 + (-3) + (-2)) retorna True
    assert triples_sum_to_zero([5, -3, 9, -2]) == True
