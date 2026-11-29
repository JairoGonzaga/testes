"""Testes gerados pela condição B (agente) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço, conforme o primeiro exemplo da docstring
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço, conforme o segundo exemplo da docstring
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Separação apenas por espaços, sem vírgulas
    assert words_string('alpha beta gamma') == ['alpha', 'beta', 'gamma']


def test_c4_r1():
    # [R1/normal] Separação apenas por vírgulas, sem espaços
    assert words_string('alpha,beta,gamma') == ['alpha', 'beta', 'gamma']


def test_c5_r1():
    # [R1/fronteira] String com uma única palavra, sem separadores
    assert words_string('Hello') == ['Hello']


def test_c6_r1():
    # [R1/fronteira] String vazia não contém palavras
    assert words_string('') == []
