"""Testes gerados pela condição B (agente) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia retorna comprimento 0 (exemplo da docstring)
    assert strlen('') == 0


def test_c2_r1():
    # [R1/normal] String 'abc' retorna comprimento 3 (exemplo da docstring)
    assert strlen('abc') == 3


def test_c3_r1():
    # [R1/fronteira] String de um único caractere retorna comprimento 1
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] String com espaços conta cada espaço como caractere
    assert strlen('a b c') == 5


def test_c5_r1():
    # [R1/normal] String com caracteres não ASCII (acentuados) conta cada caractere Unicode como um
    assert strlen('ação') == 4


def test_c6_r1():
    # [R1/normal] String longa retorna o número exato de caracteres
    assert strlen('x' * 1000) == 1000
