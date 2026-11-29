"""Testes gerados pela condição B (agente) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista em ordem crescente retorna o segundo menor elemento (exemplo da especificação)
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada retorna o segundo menor elemento (exemplo da especificação)
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c3_r1():
    # [R1/fronteira] Lista vazia não possui segundo menor elemento e deve retornar None
    assert next_smallest([]) == None


def test_c4_r1():
    # [R1/fronteira] Lista com dois elementos iguais não possui segundo menor elemento distinto e deve retornar None
    assert next_smallest([1, 1]) == None


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento não possui segundo menor elemento e deve retornar None
    assert next_smallest([7]) == None


def test_c6_r1():
    # [R1/normal] Lista com dois elementos distintos retorna o maior deles, que é o segundo menor
    assert next_smallest([3, 9]) == 9


def test_c7_r1():
    # [R1/normal] Lista com elementos repetidos no menor valor: o segundo menor é o próximo valor distinto
    assert next_smallest([1, 1, 2, 3]) == 2


def test_c8_r1():
    # [R1/normal] Lista com números negativos retorna o segundo menor elemento corretamente
    assert next_smallest([-5, -1, -3, 0]) == -3
