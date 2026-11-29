"""Testes gerados pela condição B (agente) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista com dois elementos distintos que somam zero (positivo e negativo) deve retornar True
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c2_r1():
    # [R1/normal] Lista sem nenhum par de elementos distintos somando zero deve retornar False
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c3_r1():
    # [R1/normal] Lista com números negativos e positivos repetidos mas sem par distinto somando zero deve retornar False
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c4_r1():
    # [R1/normal] Lista somente com positivos, sem par que some zero, deve retornar False
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento não possui dois elementos distintos, deve retornar False
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui dois elementos distintos, deve retornar False
    assert pairs_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Par formado pelo mesmo valor 0 em posições distintas: 0 + 0 = 0 com elementos distintos, deve retornar True
    assert pairs_sum_to_zero([0, 0]) == True


def test_c8_r1():
    # [R1/fronteira] Par de dois elementos opostos (x e -x) em lista de exatamente dois elementos deve retornar True
    assert pairs_sum_to_zero([5, -5]) == True


def test_c9_r1():
    # [R1/fronteira] Um único zero não forma par com elementos distintos, deve retornar False
    assert pairs_sum_to_zero([0]) == False


def test_c10_r1():
    # [R1/fronteira] Elemento 0 isolado com outros positivos não forma par distinto, deve retornar False
    assert pairs_sum_to_zero([0, 1, 2]) == False


def test_c11_r1():
    # [R1/normal] Valor grande com seu oposto presentes na lista deve retornar True
    assert pairs_sum_to_zero([10000000000, 1, -10000000000]) == True
