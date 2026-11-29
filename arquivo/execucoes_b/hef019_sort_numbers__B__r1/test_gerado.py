"""Testes gerados pela condição B (agente) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena três números por extenso do menor para o maior
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Entrada já ordenada permanece igual
    assert sort_numbers('zero one two three four five six seven eight nine') == 'zero one two three four five six seven eight nine'


def test_c3_r1():
    # [R1/normal] Entrada em ordem inversa é ordenada do menor para o maior
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c4_r1():
    # [R1/normal] Palavras repetidas são mantidas e ordenadas corretamente
    assert sort_numbers('five zero five one zero') == 'zero zero one five five'


def test_c5_r1():
    # [R1/fronteira] Apenas um número é retornado sem alteração
    assert sort_numbers('seven') == 'seven'


def test_c6_r1():
    # [R1/fronteira] Extremos 'zero' e 'nine' são ordenados corretamente nos dois sentidos
    assert sort_numbers('nine zero') == 'zero nine'


def test_c7_r1():
    # [R1/fronteira] Entrada vazia resulta em string vazia
    assert sort_numbers('') == ''


def test_c8_r1():
    # [R1/normal] Todos os dez números válidos misturados são ordenados
    assert sort_numbers('four two eight zero nine one seven three six five') == 'zero one two three four five six seven eight nine'
