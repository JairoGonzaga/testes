"""Testes gerados pela condição B (agente) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' desloca 2 posições para 'lm'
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
    # [R1/fronteira] Deslocamento circular: 'y' e 'z' devem dar a volta ao alfabeto, resultando em 'a' e 'b'
    assert encrypt('yz') == 'ab'


def test_c6_r1():
    # [R1/fronteira] Primeira e última letra do alfabeto: 'a' vira 'e' e 'z' vira 'b'
    assert encrypt('az') == 'eb'


def test_c7_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert encrypt('') == ''
