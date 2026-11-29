"""Testes gerados pela condição B2 (agente v2) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com vírgulas seguidas de espaço
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com seis palavras separadas por vírgula e espaço
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    assert words_string('Hello world again') == ['Hello', 'world', 'again']


def test_c4_r1():
    # [R1/normal] Palavras separadas apenas por vírgulas, sem espaços
    assert words_string('a,b,c,d') == ['a', 'b', 'c', 'd']


def test_c5_r1():
    # [R1/normal] Mistura de vírgulas sem espaço e espaços simples
    assert words_string('alpha,beta gamma,delta') == ['alpha', 'beta', 'gamma', 'delta']


def test_c6_r1():
    # [R1/normal] Uma única palavra sem separadores
    assert words_string('Python') == ['Python']


def test_c7_r1():
    # [R1/fronteira] Uma única palavra seguida de vírgula final
    assert words_string('Python,') == ['Python']


def test_c8_r1():
    # [R1/fronteira] Duas palavras, o mínimo de separação por vírgula
    assert words_string('x,y') == ['x', 'y']


def test_c9_r1():
    # [R1/fronteira] Duas palavras, o mínimo de separação por espaço
    assert words_string('x y') == ['x', 'y']


def test_c10_r1():
    # [R1/fronteira] Palavra de um único caractere
    assert words_string('a') == ['a']


def test_c11_r1():
    # [R1/fronteira] Lista de palavras com um único caractere cada
    assert words_string('a, b, c') == ['a', 'b', 'c']


def test_c12_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas preservadas
    assert words_string('ABC, def, GhI') == ['ABC', 'def', 'GhI']


def test_c13_r1():
    # [R1/normal] Palavras contendo dígitos
    assert words_string('abc1, 2def, 333') == ['abc1', '2def', '333']


def test_c14_r1():
    # [R1/normal] Palavras com caracteres acentuados preservados
    assert words_string('café, pão, açúcar') == ['café', 'pão', 'açúcar']


def test_c15_r1():
    # [R1/normal] Muitas palavras separadas por vírgula e espaço
    assert words_string('one, two, three, four, five, six, seven, eight, nine, ten') == ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']


def test_c16_r1():
    # [R1/normal] Palavras com hífen ou apóstrofo permanecem inteiras
    assert words_string("well-known, don't, state-of-art") == ['well-known', "don't", 'state-of-art']


def test_c17_r1():
    # [R1/normal] Palavras que são nomes próprios em frase real
    assert words_string('Maria, João, Ana') == ['Maria', 'João', 'Ana']


def test_c18_r1():
    # [R1/normal] Frase com vírgula e espaço variados entre palavras
    assert words_string('red,green blue, yellow') == ['red', 'green', 'blue', 'yellow']


def test_c19_r1():
    # [R1/normal] Retorno deve ser uma lista de strings
    assert words_string('cat dog') == ['cat', 'dog']


def test_c20_r1():
    # [R1/normal] Palavra repetida aparece repetida no resultado na mesma ordem
    assert words_string('go, go, go') == ['go', 'go', 'go']


def test_c21_r1():
    # [R1/normal] Ordem original das palavras é preservada
    assert words_string('zeta, alpha, mu') == ['zeta', 'alpha', 'mu']
