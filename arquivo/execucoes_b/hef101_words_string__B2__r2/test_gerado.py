"""Testes gerados pela condição B2 (agente v2) para hef101_words_string."""

import math

import pytest

from alvo import words_string


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com vírgulas e espaços misturados
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com seis palavras separadas por vírgula e espaço
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_c3_r1():
    # [R1/normal] Palavras separadas apenas por espaços
    assert words_string('alpha beta gamma') == ['alpha', 'beta', 'gamma']


def test_c4_r1():
    # [R1/normal] Palavras separadas apenas por vírgulas, sem espaços
    assert words_string('a,b,c,d') == ['a', 'b', 'c', 'd']


def test_c5_r1():
    # [R1/normal] Separadores mistos sem espaço após vírgula
    assert words_string('red,green blue,yellow') == ['red', 'green', 'blue', 'yellow']


def test_c6_r1():
    # [R1/normal] Uma única palavra sem separadores
    assert words_string('hello') == ['hello']


def test_c7_r1():
    # [R1/normal] Uma única palavra seguida de vírgula
    assert words_string('hello,') == ['hello']


def test_c8_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas preservadas
    assert words_string('Python Is Fun') == ['Python', 'Is', 'Fun']


def test_c9_r1():
    # [R1/normal] Palavras contendo dígitos
    assert words_string('abc1, 23def, x9y') == ['abc1', '23def', 'x9y']


def test_c10_r1():
    # [R1/normal] Palavras com caracteres acentuados
    assert words_string('café, árvore, coração') == ['café', 'árvore', 'coração']


def test_c11_r1():
    # [R1/normal] Palavras separadas por múltiplos espaços consecutivos entre elas
    assert words_string('uno  dos   tres') == ['uno', 'dos', 'tres']


def test_c12_r1():
    # [R1/fronteira] Duas palavras no limite inferior de separação por vírgula
    assert words_string('x,y') == ['x', 'y']


def test_c13_r1():
    # [R1/fronteira] Duas palavras separadas por um único espaço
    assert words_string('x y') == ['x', 'y']


def test_c14_r1():
    # [R1/fronteira] Palavra de um único caractere em cada posição
    assert words_string('a b c') == ['a', 'b', 'c']


def test_c15_r1():
    # [R1/fronteira] Palavra de um único caractere como único item
    assert words_string('a') == ['a']


def test_c17_r1():
    # [R1/invalida] String vazia não contém palavras
    assert words_string('') == []


def test_c18_r1():
    # [R1/fronteira] String composta apenas por espaços
    assert words_string('   ') == []


def test_c19_r1():
    # [R1/fronteira] Espaços no início e no fim da string
    assert words_string('  hello world  ') == ['hello', 'world']


def test_c20_r1():
    # [R1/normal] Vírgula no início da string
    assert words_string(',one,two') == ['one', 'two']


def test_c21_r1():
    # [R1/normal] Vírgula no final da string
    assert words_string('one,two,') == ['one', 'two']


def test_c22_r1():
    # [R1/invalida] Entrada não textual (None) não é string válida
    with pytest.raises(TypeError):
        words_string(None)
