"""Testes gerados pela condição B (agente) para hef051_remove_vowels."""

import math

import pytest

from alvo import remove_vowels


def test_c1_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert remove_vowels('') == ''


def test_c2_r1():
    # [R1/normal] Remove vogais minúsculas preservando consoantes e quebras de linha
    assert remove_vowels('abcdef\nghijklm') == 'bcdf\nghjklm'


def test_c3_r1():
    # [R1/normal] Remove vogais minúsculas de uma palavra simples
    assert remove_vowels('abcdef') == 'bcdf'


def test_c4_r1():
    # [R1/fronteira] String composta apenas por vogais resulta em string vazia
    assert remove_vowels('aaaaa') == ''


def test_c5_r1():
    # [R1/normal] Remove vogais maiúsculas e minúsculas, preservando consoantes maiúsculas
    assert remove_vowels('aaBAA') == 'B'


def test_c6_r1():
    # [R1/normal] String sem vogais é retornada inalterada
    assert remove_vowels('zbcd') == 'zbcd'
