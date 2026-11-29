"""Testes gerados pela condição B (agente) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena três números por extenso do menor para o maior
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Ordena todos os dígitos de zero a nove a partir de entrada embaralhada
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c3_r1():
    # [R1/normal] Entrada já ordenada permanece inalterada
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_c4_r1():
    # [R1/normal] Palavras repetidas são mantidas e ordenadas adjacentes
    assert sort_numbers('five zero five one zero') == 'zero zero one five five'


def test_c5_r1():
    # [R1/fronteira] Entrada com um único número é devolvida sem alteração
    assert sort_numbers('seven') == 'seven'


def test_c6_r1():
    # [R1/fronteira] Menor e maior valores válidos (zero e nine) são ordenados corretamente nas extremidades
    assert sort_numbers('nine zero') == 'zero nine'


def test_c7_r1():
    # [R1/fronteira] Cadeia vazia produz cadeia vazia
    assert sort_numbers('') == ''


def test_c8_r1():
    # [R1/normal] Ordenação ocorre pelo valor numérico e não pela ordem alfabética das palavras (eight deve vir antes de nine e five antes de four somente pela ordem numérica)
    assert sort_numbers('nine four eight zero') == 'zero four eight nine'
