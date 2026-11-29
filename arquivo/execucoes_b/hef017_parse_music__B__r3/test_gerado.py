"""Testes gerados pela condição B (agente) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de semínima, mínima e semibreve com sequência completa
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Apenas uma semibreve 'o' deve resultar em 4 tempos
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Apenas uma mínima 'o|' deve resultar em 2 tempos
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Apenas uma semínima '.|' deve resultar em 1 tempo
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/normal] Sequência somente de semibreves separadas por espaço
    assert parse_music('o o o') == [4, 4, 4]


def test_c6_r1():
    # [R1/normal] Sequência somente de mínimas separadas por espaço
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_c7_r1():
    # [R1/normal] Sequência somente de semínimas separadas por espaço
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_c8_r1():
    # [R1/fronteira] String vazia não contém notas e deve resultar em lista vazia
    assert parse_music('') == []


def test_c9_r1():
    # [R1/fronteira] String somente com espaços não contém notas e deve resultar em lista vazia
    assert parse_music('   ') == []


def test_c10_r1():
    # [R1/fronteira] Espaços extras entre notas não devem alterar o resultado
    assert parse_music('o   o|  .|') == [4, 2, 1]


def test_c11_r1():
    # [R1/fronteira] Espaços no início e no fim da string não devem gerar elementos extras
    assert parse_music('  o .|  ') == [4, 1]
