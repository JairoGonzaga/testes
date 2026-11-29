"""Testes gerados pela condição B (agente) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' desloca cada letra em 4 posições (2 x 2) resultando em 'lm'
    assert encrypt('hi') == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' resulta em 'ewhjklnop'
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' resulta em 'kj'
    assert encrypt('gf') == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' resulta em 'ix'
    assert encrypt('et') == 'ix'


def test_c5_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert encrypt('') == ''


def test_c6_r1():
    # [R1/fronteira] Letra 'z' deve dar a volta no alfabeto: z + 4 = 'd'
    assert encrypt('z') == 'd'


def test_c7_r1():
    # [R1/fronteira] Letra 'w' deve dar a volta no alfabeto: w + 4 = 'a'
    assert encrypt('w') == 'a'


def test_c8_r1():
    # [R1/fronteira] Letra 'a' desloca para 'e' (início do alfabeto)
    assert encrypt('a') == 'e'


def test_c9_r1():
    # [R1/fronteira] Letra 'v' (última posição sem volta) desloca para 'z'
    assert encrypt('v') == 'z'
