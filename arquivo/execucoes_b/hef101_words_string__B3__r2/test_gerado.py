"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Palavras separadas por vírgula e espaço, exemplo da docstring
    r = words_string('Hi, my name is John')
    assert type(r).__name__ == 'list'
    assert r == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Seis palavras separadas por vírgula e espaço, exemplo da docstring
    r = words_string('One, two, three, four, five, six')
    assert type(r).__name__ == 'list'
    assert r == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    r = words_string('alpha beta gamma')
    assert type(r).__name__ == 'list'
    assert r == ['alpha', 'beta', 'gamma']


def test_c4_r1():
    # [R1/normal] Palavras separadas apenas por vírgulas
    r = words_string('red,green,blue')
    assert type(r).__name__ == 'list'
    assert r == ['red', 'green', 'blue']


def test_c5_r1():
    # [R1/normal] Mistura de vírgulas e espaços entre palavras
    r = words_string('a, b c,d e')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c', 'd', 'e']


def test_c6_r1():
    # [R1/normal] Uma única palavra, sem separadores
    r = words_string('hello')
    assert type(r).__name__ == 'list'
    assert r == ['hello']


def test_c7_r1():
    # [R1/normal] Duas palavras separadas por vírgula e espaço
    r = words_string('yes, no')
    assert type(r).__name__ == 'list'
    assert r == ['yes', 'no']


def test_c8_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas preservadas
    r = words_string('Python Java Rust')
    assert type(r).__name__ == 'list'
    assert r == ['Python', 'Java', 'Rust']


def test_c9_r1():
    # [R1/normal] Palavras contendo dígitos
    r = words_string('test1, test2 test3')
    assert type(r).__name__ == 'list'
    assert r == ['test1', 'test2', 'test3']


def test_c10_r1():
    # [R1/normal] Espaços múltiplos entre palavras
    r = words_string('one   two    three')
    assert type(r).__name__ == 'list'
    assert r == ['one', 'two', 'three']


def test_c11_r1():
    # [R1/fronteira] String vazia, sem palavras
    r = words_string('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] String composta somente por espaços
    r = words_string('   ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Vírgula seguida de espaço no início da string
    r = words_string(', start here')
    assert type(r).__name__ == 'list'
    assert r == ['start', 'here']


def test_c14_r1():
    # [R1/fronteira] Vírgula seguida de espaço no final da string
    r = words_string('end here, ')
    assert type(r).__name__ == 'list'
    assert r == ['end', 'here']


def test_c15_r1():
    # [R1/fronteira] Espaço no início e no final da string
    r = words_string('  padded words  ')
    assert type(r).__name__ == 'list'
    assert r == ['padded', 'words']


def test_c16_r1():
    # [R1/fronteira] Um único caractere como palavra
    r = words_string('a')
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c17_r1():
    # [R1/fronteira] Duas vírgulas consecutivas entre palavras
    r = words_string('x,,y')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'y']


def test_c20_r1():
    # [R1/normal] Palavras com pontuação interna preservada como parte da palavra
    r = words_string("don't, stop-now")
    assert type(r).__name__ == 'list'
    assert r == ["don't", 'stop-now']


def test_c21_r1():
    # [R1/normal] Sequência longa de palavras separadas por vírgula e espaço
    r = words_string('a, b, c, d, e, f, g, h')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
