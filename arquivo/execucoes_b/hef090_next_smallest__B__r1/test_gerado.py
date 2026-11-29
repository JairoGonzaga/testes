"""Testes gerados pela condição B (agente) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista em ordem crescente retorna o 2º menor elemento (2)
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada retorna o 2º menor elemento, não o 2º da posição
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_c3_r1():
    # [R1/invalida] Lista vazia não possui 2º menor elemento, deve retornar None
    assert next_smallest([]) == None


def test_c4_r1():
    # [R1/fronteira] Duas ocorrências do mesmo valor não formam 2º menor distinto, deve retornar None
    assert next_smallest([1, 1]) == None


def test_c5_r1():
    # [R1/fronteira] Lista com apenas um elemento não possui 2º menor, deve retornar None
    assert next_smallest([7]) == None


def test_c6_r1():
    # [R1/fronteira] Lista com dois elementos distintos retorna o maior deles como 2º menor
    assert next_smallest([9, 3]) == 9


def test_c7_r1():
    # [R1/normal] Valores repetidos antes do 2º menor distinto são ignorados na contagem de distintos
    assert next_smallest([1, 1, 2, 2, 3]) == 2


def test_c8_r1():
    # [R1/normal] Lista com números negativos retorna corretamente o 2º menor
    assert next_smallest([-5, -1, -3, 0]) == -3
