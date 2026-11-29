"""Testes gerados pela condição B (agente) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] n = 0 deve retornar apenas '0', sem separadores
    assert string_sequence(0) == '0'


def test_c2_r1():
    # [R1/normal] n = 5 deve retornar a sequência '0' até '5' separada por espaços, incluindo o limite superior
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_c3_r1():
    # [R1/normal] n = 1 deve retornar '0 1', verificando o menor caso com mais de um número
    assert string_sequence(1) == '0 1'


def test_c4_r1():
    # [R1/normal] n = 10 deve incluir o número 10 como último elemento, sem espaço final
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_c5_r1():
    # [R1/normal] a resposta deve ser delimitada por espaços simples: cada separador é exatamente um espaço
    assert string_sequence(3) == '0 1 2 3'
