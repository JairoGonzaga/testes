"""Testes gerados pela condição B (agente) para hef017_parse_music."""

import math

import pytest

from alvo import parse_music


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: mistura de semínima, mínima, semibreve e pausas de notas inteiras
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_c2_r1():
    # [R1/normal] Apenas uma nota inteira ('o') deve resultar em 4 tempos
    assert parse_music('o') == [4]


def test_c3_r1():
    # [R1/normal] Apenas uma meia nota ('o|') deve resultar em 2 tempos
    assert parse_music('o|') == [2]


def test_c4_r1():
    # [R1/normal] Apenas uma semínima ('.|') deve resultar em 1 tempo
    assert parse_music('.|') == [1]


def test_c5_r1():
    # [R1/fronteira] String vazia não contém notas e deve resultar em lista vazia
    assert parse_music('') == []


def test_c6_r1():
    # [R1/normal] Sequência somente de semínimas, verificando a ordem de saída
    assert parse_music('.| .| .|') == [1, 1, 1]


def test_c7_r1():
    # [R1/normal] Sequência somente de notas inteiras, verificando a ordem de saída
    assert parse_music('o o o') == [4, 4, 4]


def test_c8_r1():
    # [R1/normal] Notas de duração diferente em ordem invertida à do exemplo, verificando que cada símbolo mapeia para seus tempos
    assert parse_music('.| o| o') == [1, 2, 4]
