"""Testes gerados pela condição B (agente) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' desloca cada letra 4 posições (2*2) para frente, resultando em 'lm'
    assert encrypt('hi') == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'asdfghjkl' rotacionado 4 posições resulta em 'ewhjklnop'
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' resulta em 'kj'
    assert encrypt('gf') == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' resulta em 'ix'
    assert encrypt('et') == 'ix'


def test_c5_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    assert encrypt('') == ''


def test_c6_r1():
    # [R1/fronteira] Letra 'z' com deslocamento de 4 posições deve dar volta ao início do alfabeto, resultando em 'd'
    assert encrypt('z') == 'd'


def test_c7_r1():
    # [R1/fronteira] Letras 'v', 'w', 'x', 'y', 'z' cruzam o fim do alfabeto e devem dar a volta: 'vwxyz' resulta em 'zabcd'
    assert encrypt('vwxyz') == 'zabcd'


def test_c8_r1():
    # [R1/fronteira] Letra 'a' (início do alfabeto) desloca 4 posições para 'e'
    assert encrypt('a') == 'e'
