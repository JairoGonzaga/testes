"""Testes gerados pela condição B (agente) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] Limite inferior n=0 deve retornar apenas '0' (exemplo da docstring)
    assert string_sequence(0) == '0'


def test_c2_r1():
    # [R1/normal] n=5 deve retornar a sequência '0' a '5' separada por espaços (exemplo da docstring)
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_c3_r1():
    # [R1/normal] n=1 deve retornar '0 1', verificando o menor caso com mais de um número
    assert string_sequence(1) == '0 1'


def test_c4_r1():
    # [R1/normal] n=10 deve incluir o limite superior inclusive, terminando em '10'
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'
