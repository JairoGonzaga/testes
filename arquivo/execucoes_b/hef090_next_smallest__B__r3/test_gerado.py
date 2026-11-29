"""Testes gerados pela condição B (agente) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista em ordem crescente retorna o 2º menor elemento (exemplo da especificação)
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada retorna o 2º menor elemento (exemplo da especificação)
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c3_r1():
    # [R1/fronteira] Lista vazia não possui 2º menor elemento, retorna None (exemplo da especificação)
    assert next_smallest([]) == None


def test_c4_r1():
    # [R1/fronteira] Lista com elementos iguais não possui 2º menor elemento distinto, retorna None (exemplo da especificação)
    assert next_smallest([1, 1]) == None


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento não possui 2º menor elemento, retorna None
    assert next_smallest([7]) == None


def test_c6_r1():
    # [R1/fronteira] Lista com exatamente dois elementos distintos retorna o maior deles, que é o 2º menor
    assert next_smallest([9, 3]) == 9
