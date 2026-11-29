"""Testes gerados pela condição B (agente) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Retorna a palavra com mais caracteres únicos ("string" tem 6 únicos, maior que "name" e "of")
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate em caracteres únicos: retorna a de ordem lexicográfica menor ("enam" < "game" < "name")
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com caracteres repetidos tem menos caracteres únicos; retorna a de maior contagem de únicos
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'aaaaaaa'


def test_c4_r1():
    # [R1/fronteira] Lista com uma única palavra retorna essa própria palavra
    assert find_max(['abc']) == 'abc'


def test_c5_r1():
    # [R1/fronteira] Todas as palavras com a mesma quantidade de únicos: retorna a menor lexicograficamente
    assert find_max(['zz', 'ab', 'ba']) == 'ab'


def test_c6_r1():
    # [R1/normal] Desempate lexicográfico considera a ordem entre palavras de mesmo tamanho de únicos mesmo quando a maior está no início
    assert find_max(['xyz', 'abc', 'mno']) == 'abc'
