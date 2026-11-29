"""Testes gerados pela condição B (agente) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena três números por extenso do menor para o maior
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Lista já ordenada permanece inalterada
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente é invertida para ordem crescente
    assert sort_numbers('nine eight seven') == 'seven eight nine'


def test_c4_r1():
    # [R1/normal] Todos os dez valores válidos em ordem embaralhada são ordenados corretamente
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c5_r1():
    # [R1/fronteira] Valor mínimo 'zero' é colocado primeiro
    assert sort_numbers('nine zero') == 'zero nine'


def test_c6_r1():
    # [R1/fronteira] Valor máximo 'nine' é colocado por último
    assert sort_numbers('nine one') == 'one nine'


def test_c7_r1():
    # [R1/fronteira] Entrada com um único número é devolvida sem alteração
    assert sort_numbers('five') == 'five'


def test_c8_r1():
    # [R1/fronteira] Números repetidos são mantidos e ordenados juntos
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_c9_r1():
    # [R1/fronteira] Entrada vazia resulta em string vazia
    assert sort_numbers('') == ''
