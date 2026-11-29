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
    # [R1/normal] Lista de palavras separadas por vírgula e espaço (exemplo da docstring)
    r = words_string('One, two, three, four, five, six')
    assert type(r).__name__ == 'list'
    assert r == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Duas palavras separadas apenas por espaço
    r = words_string('hello world')
    assert type(r).__name__ == 'list'
    assert r == ['hello', 'world']


def test_c4_r1():
    # [R1/normal] Duas palavras separadas apenas por vírgula, sem espaço
    r = words_string('a,b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c5_r1():
    # [R1/normal] Vírgula seguida de espaço como separador
    r = words_string('a, b')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c6_r1():
    # [R1/normal] Mistura de vírgulas e espaços como separadores em sequência
    r = words_string('x,y z,w')
    assert type(r).__name__ == 'list'
    assert r == ['x', 'y', 'z', 'w']


def test_c7_r1():
    # [R1/normal] Uma única palavra sem separadores
    r = words_string('alpha')
    assert type(r).__name__ == 'list'
    assert r == ['alpha']


def test_c8_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas preservadas
    r = words_string('Python, JAVA, rust')
    assert type(r).__name__ == 'list'
    assert r == ['Python', 'JAVA', 'rust']


def test_c9_r1():
    # [R1/normal] Palavras contendo dígitos e pontuação interna
    r = words_string('item1, item2 item3')
    assert type(r).__name__ == 'list'
    assert r == ['item1', 'item2', 'item3']


def test_c10_r1():
    # [R1/fronteira] String vazia: nenhuma palavra
    r = words_string('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Apenas um espaço, sem palavras
    r = words_string(' ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Apenas uma vírgula, sem palavras
    r = words_string(',')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Espaços no início e no fim da string
    r = words_string('  hi there  ')
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'there']


def test_c14_r1():
    # [R1/fronteira] Vírgula no início da string
    r = words_string(',first, second')
    assert type(r).__name__ == 'list'
    assert r == ['first', 'second']


def test_c15_r1():
    # [R1/fronteira] Vírgula no fim da string
    r = words_string('first, second,')
    assert type(r).__name__ == 'list'
    assert r == ['first', 'second']


def test_c16_r1():
    # [R1/fronteira] Separadores repetidos entre duas palavras
    r = words_string('one,,two  three')
    assert type(r).__name__ == 'list'
    assert r == ['one', 'two', 'three']


def test_c17_r1():
    # [R1/fronteira] Tabulação ou quebra de linha não é separador definido pela regra
    r = words_string('a\tb')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b']


def test_c18_r1():
    # [R1/fronteira] Palavra de um único caractere separada por vírgula
    r = words_string('a, b, c')
    assert type(r).__name__ == 'list'
    assert r == ['a', 'b', 'c']


def test_c19_r1():
    # [R1/fronteira] Palavra longa com muitos caracteres
    r = words_string('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'list'
    assert r == ['abcdefghijklmnopqrstuvwxyz']
