"""Testes gerados pela condição B (agente) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista com dois elementos distintos que somam zero (positivo e negativo) deve retornar True
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c2_r1():
    # [R1/normal] Lista sem nenhum par que some zero deve retornar False
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c3_r1():
    # [R1/normal] Lista com valor negativo que casa com duplicata positiva, mas sem par distinto que some zero, deve retornar False
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c4_r1():
    # [R1/normal] Lista somente com valores positivos crescentes, sem par que some zero, deve retornar False
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento não possui dois elementos distintos, deve retornar False
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia não possui dois elementos distintos, deve retornar False
    assert pairs_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Lista com dois elementos que somam zero (x e -x) deve retornar True
    assert pairs_sum_to_zero([5, -5]) == True


def test_c8_r1():
    # [R1/fronteira] Lista com zero repetido: dois zeros são elementos distintos (posições diferentes) somando zero, deve retornar True
    assert pairs_sum_to_zero([0, 0]) == True


def test_c9_r1():
    # [R1/fronteira] Um único zero não forma par distinto consigo mesmo, deve retornar False
    assert pairs_sum_to_zero([0]) == False


def test_c10_r1():
    # [R1/fronteira] Um valor isolado igual a zero junto de outros valores sem par oposto deve retornar False
    assert pairs_sum_to_zero([0, 1, 2]) == False


def test_c11_r1():
    # [R1/fronteira] Par que soma zero no fim da lista deve ser detectado, deve retornar True
    assert pairs_sum_to_zero([10, 20, 30, -30]) == True


def test_c12_r1():
    # [R1/fronteira] Par que soma zero com elementos grandes deve ser detectado, deve retornar True
    assert pairs_sum_to_zero([10**30, -(10**30)]) == True
