"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço (exemplo da docstring)
    r = words_string('Hi, my name is John')
    assert type(r).__name__ == 'list'
    assert r == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Seis palavras separadas por vírgula e espaço (exemplo da docstring)
    r = words_string('One, two, three, four, five, six')
    assert type(r).__name__ == 'list'
    assert r == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    r = words_string('a b c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c4_r1():
    # [R1/normal] Palavras separadas apenas por vírgulas
    r = words_string('a,b,c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c5_r1():
    # [R1/normal] Uma única palavra sem separadores
    r = words_string('hello')
    assert type(r).__name__ == 'list'
    assert r == ['hello']


def test_c6_r1():
    # [R1/normal] Vírgula seguida de espaço como separador misto
    r = words_string('x, y')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'y']


def test_c7_r1():
    # [R1/normal] Duas palavras separadas por espaço
    r = words_string('alpha beta')
    assert type(r).__name__ == 'list'
    assert r == ['alpha', 'beta']


def test_c8_r1():
    # [R1/normal] Mistura de vírgulas e espaços em sequência
    r = words_string('one,two three,four')
    assert type(r).__name__ == 'list'
    assert r == ['one', 'two', 'three', 'four']


def test_c9_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas preservadas
    r = words_string('Ab, CD, eF')
    assert type(r).__name__ == 'list'
    assert r == ['Ab', 'CD', 'eF']


def test_c10_r1():
    # [R1/normal] Palavras com dígitos
    r = words_string('r2d2, c3po')
    assert type(r).__name__ == 'list'
    assert r == ['r2d2', 'c3po']


def test_c11_r1():
    # [R1/fronteira] String com uma única letra
    r = words_string('a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c12_r1():
    # [R1/fronteira] Duas palavras de uma letra separadas por vírgula
    r = words_string('a,b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c13_r1():
    # [R1/fronteira] Duas palavras de uma letra separadas por espaço
    r = words_string('a b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c14_r1():
    # [R1/fronteira] Vírgula seguida de espaço sem palavras entre elas, como separador único
    r = words_string('a, b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c15_r1():
    # [R1/fronteira] Palavra longa isolada
    r = words_string('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'list'
    assert r == ['abcdefghijklmnopqrstuvwxyz']


def test_c16_r1():
    # [R1/fronteira] Muitas palavras curtas (cinco) para verificar contagem
    r = words_string('1, 2, 3, 4, 5')
    assert type(r).__name__ == 'list'
    assert r == ['1', '2', '3', '4', '5']


def test_c17_r1():
    # [R1/invalida] String vazia, sem palavras a extrair
    r = words_string('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/invalida] Apenas espaços, sem palavras
    r = words_string('   ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] Apenas vírgulas, sem palavras
    r = words_string(',,,')
    assert type(r).__name__ == 'list'
    assert r == []
