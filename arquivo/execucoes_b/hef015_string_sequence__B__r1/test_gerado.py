"""Testes gerados pela condição B (agente) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] Limite inferior: n=0 deve retornar apenas '0'
    assert string_sequence(0) == '0'


def test_c2_r1():
    # [R1/normal] Sequência de 0 até 5 inclusive, separada por espaços (exemplo da docstring)
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_c3_r1():
    # [R1/normal] n=1 deve retornar '0 1' (menor caso com mais de um elemento, verifica inclusividade do limite superior)
    assert string_sequence(1) == '0 1'


def test_c4_r1():
    # [R1/normal] n=10 verifica a sequência completa, incluindo números de dois dígitos, separada por espaços
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'
