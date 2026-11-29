"""Testes gerados pela condição B (agente) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de semínima, mínima e semibreve com separadores de espaço
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Apenas semibreve 'o' retorna lista com o valor 4
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Apenas mínima 'o|' retorna lista com o valor 2
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Apenas semínima '.|' retorna lista com o valor 1
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/fronteira] String vazia não contém notas e deve retornar lista vazia
    assert parse_music('') == []


def test_c6_r1():
    # [R1/normal] Notas sem separadores de espaço (cada nota ainda identificada pelo seu símbolo)
    assert parse_music('oo|.|') == [4, 2, 1]


def test_c7_r1():
    # [R1/normal] Sequência com apenas semibreves repetidas mantém o valor 4 para cada nota
    assert parse_music('o o o') == [4, 4, 4]


def test_c8_r1():
    # [R1/normal] Sequência com apenas semínimas repetidas mantém o valor 1 para cada nota
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_c9_r1():
    # [R1/normal] Sequência com apenas mínimas repetidas mantém o valor 2 para cada nota
    assert parse_music('o| o|') == [2, 2]
