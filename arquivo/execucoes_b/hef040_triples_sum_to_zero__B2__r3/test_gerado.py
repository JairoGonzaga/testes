"""Testes gerados pela condição B2 (agente v2) para hef040_triples_sum_to_zero."""

import math

import pytest

from alvo import triples_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista sem nenhum trio que some zero (exemplo da docstring) deve retornar False
    assert triples_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Existe trio distinto de elementos somando zero (1 + (-2) + 1 com índices distintos) deve retornar True (exemplo da docstring)
    assert triples_sum_to_zero([1, 3, -2, 1]) == True


def test_c3_r1():
    # [R1/normal] Lista de números positivos sem trio somando zero deve retornar False (exemplo da docstring)
    assert triples_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Trio 2 + (-5) + 3 soma zero em lista mais longa deve retornar True (exemplo da docstring)
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento não forma trio distinto e deve retornar False (exemplo da docstring)
    assert triples_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui três elementos distintos e deve retornar False
    assert triples_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com exatamente dois elementos não forma trio e deve retornar False
    assert triples_sum_to_zero([0, 0]) == False


def test_c8_r1():
    # [R1/fronteira] Exatamente três elementos que somam zero (1, 2, -3) deve retornar True
    assert triples_sum_to_zero([1, 2, -3]) == True


def test_c9_r1():
    # [R1/fronteira] Exatamente três elementos que não somam zero (1, 2, 3) deve retornar False
    assert triples_sum_to_zero([1, 2, 3]) == False


def test_c10_r1():
    # [R1/fronteira] Três zeros são três elementos distintos (posições distintas) somando zero e devem retornar True
    assert triples_sum_to_zero([0, 0, 0]) == True


def test_c11_r1():
    # [R1/fronteira] Dois zeros e um elemento não nulo: soma de três elementos distintos não é zero, deve retornar False
    assert triples_sum_to_zero([0, 0, 5]) == False


def test_c12_r1():
    # [R1/normal] Apenas dois elementos distintos somam zero, mas não há terceiro elemento; deve retornar False
    assert triples_sum_to_zero([1, -1]) == False


def test_c13_r1():
    # [R1/normal] Todos os elementos negativos sem trio somando zero deve retornar False
    assert triples_sum_to_zero([-1, -2, -3, -4]) == False


def test_c14_r1():
    # [R1/normal] Trio somando zero composto só por negativos e um positivo (-4 + 1 + 3) deve retornar True
    assert triples_sum_to_zero([-4, 1, 3]) == True


def test_c15_r1():
    # [R1/normal] Trio somando zero no fim da lista deve ser detectado (4, 6, -10)
    assert triples_sum_to_zero([9, 8, 7, 4, 6, -10]) == True


def test_c16_r1():
    # [R1/normal] Trio somando zero no início da lista deve ser detectado (-5, 2, 3)
    assert triples_sum_to_zero([-5, 2, 3, 10, 20]) == True


def test_c17_r1():
    # [R1/normal] Lista com valores grandes sem trio somando zero deve retornar False
    assert triples_sum_to_zero([1000, 2000, 3000, 4000]) == False


def test_c18_r1():
    # [R1/normal] Lista com soma de dois elementos igual a zero mas sem terceiro complementar deve retornar False
    assert triples_sum_to_zero([5, -5, 10, 20]) == False


def test_c19_r1():
    # [R1/normal] Lista com elementos repetidos que formam trio somando zero (2, 2, -4) deve retornar True
    assert triples_sum_to_zero([2, 2, -4]) == True


def test_c20_r1():
    # [R1/normal] Lista com muitos elementos onde nenhum trio distinto soma zero deve retornar False
    assert triples_sum_to_zero([1, 2, 4, 8, 16, 32]) == False


def test_c21_r1():
    # [R1/fronteira] Dois zeros e um -0 não nulo: elementos distintos somando zero apenas com 0+0+0 requer três zeros; com [0, 0] não há trio
    assert triples_sum_to_zero([0, 0, 1, -1]) == True
