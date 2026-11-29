"""Testes gerados pela condição B (agente) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço, conforme exemplo da docstring
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Seis palavras separadas por vírgula e espaço, conforme exemplo da docstring
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    assert words_string('Hi my name') == ['Hi', 'my', 'name']


def test_c4_r1():
    # [R1/normal] Palavra única sem separadores
    assert words_string('Hello') == ['Hello']


def test_c5_r1():
    # [R1/fronteira] String vazia não contém palavras, retorna lista vazia
    assert words_string('') == []
