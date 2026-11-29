"""Testes gerados pela condição B (agente) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia deve retornar comprimento 0 (exemplo da docstring)
    assert strlen('') == 0


def test_c2_r1():
    # [R1/normal] String 'abc' deve retornar comprimento 3 (exemplo da docstring)
    assert strlen('abc') == 3


def test_c3_r1():
    # [R1/fronteira] String com um único caractere deve retornar comprimento 1
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] String com espaços deve contar cada espaço como caractere
    assert strlen('a b c') == 5


def test_c5_r1():
    # [R1/normal] String com caracteres não ASCII deve contar caracteres (code points), não bytes
    assert strlen('ação') == 4
