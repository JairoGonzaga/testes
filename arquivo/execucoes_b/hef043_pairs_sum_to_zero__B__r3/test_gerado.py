"""Testes gerados pela condição B (agente) para hef043_pairs_sum_to_zero."""

import math

import pytest

from alvo import pairs_sum_to_zero


def test_c1_r1():
    # [R1/normal] Lista sem nenhum par de elementos distintos somando zero (exemplo 1 da docstring, inclui zero isolado)
    assert pairs_sum_to_zero([1, 3, 5, 0]) == False


def test_c2_r1():
    # [R1/normal] Lista com elementos repetidos mas sem par distinto somando zero (exemplo 2 da docstring)
    assert pairs_sum_to_zero([1, 3, -2, 1]) == False


def test_c3_r1():
    # [R1/normal] Lista de inteiros positivos crescentes, nenhum par soma zero (exemplo 3 da docstring)
    assert pairs_sum_to_zero([1, 2, 3, 7]) == False


def test_c4_r1():
    # [R1/normal] Lista contendo o par 2 e -2... no caso da docstring, par -5 e 5 somando zero (exemplo 4 da docstring)
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) == True


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento: não há dois elementos distintos, retorna False (exemplo 5 da docstring)
    assert pairs_sum_to_zero([1]) == False


def test_c6_r1():
    # [R1/fronteira] Lista vazia: não há dois elementos distintos, deve retornar False
    assert pairs_sum_to_zero([]) == False


def test_c7_r1():
    # [R1/fronteira] Par mínimo válido com dois elementos opostos, deve retornar True
    assert pairs_sum_to_zero([-1, 1]) == True


def test_c8_r1():
    # [R1/fronteira] Dois zeros são elementos distintos (posições diferentes) que somam zero, deve retornar True
    assert pairs_sum_to_zero([0, 0]) == True


def test_c9_r1():
    # [R1/fronteira] Um único zero não forma par distinto consigo mesmo, deve retornar False
    assert pairs_sum_to_zero([0]) == False


def test_c10_r1():
    # [R1/fronteira] Elemento isolado 0 com outros positivos, sem par somando zero, deve retornar False
    assert pairs_sum_to_zero([0, 1, 2]) == False


def test_c11_r1():
    # [R1/normal] Par de opostos no início e no fim da lista, deve retornar True
    assert pairs_sum_to_zero([10, 4, 6, -10]) == True


def test_c12_r1():
    # [R1/normal] Lista apenas com negativos, nenhum par soma zero, deve retornar False
    assert pairs_sum_to_zero([-1, -2, -3]) == False


def test_c13_r1():
    # [R1/normal] Par de opostos grandes, deve retornar True
    assert pairs_sum_to_zero([1000000, -1000000]) == True
