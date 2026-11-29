"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: apenas 'is' tem comprimento primo (2)
    r = words_in_sentence('This is a test')
    assert type(r).__name__ == 'str'
    assert r == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 'go' e 'for' têm comprimento primo
    r = words_in_sentence('lets go for swimming')
    assert type(r).__name__ == 'str'
    assert r == 'go for'


def test_c3_r1():
    # [R1/fronteira] Palavra de comprimento 1 (não primo) não deve ser incluída
    r = words_in_sentence('a')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/fronteira] Palavra de comprimento 2 (menor primo) deve ser incluída
    r = words_in_sentence('ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c5_r1():
    # [R1/fronteira] Palavra de comprimento 3 (primo) deve ser incluída
    r = words_in_sentence('abc')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c6_r1():
    # [R1/fronteira] Palavra de comprimento 4 (não primo) não deve ser incluída
    r = words_in_sentence('abcd')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Palavra de comprimento 5 (primo) deve ser incluída
    r = words_in_sentence('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'abcde'


def test_c8_r1():
    # [R1/fronteira] Palavra de comprimento 6 (não primo) não deve ser incluída
    r = words_in_sentence('abcdef')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/fronteira] Palavra de comprimento 7 (primo) deve ser incluída
    r = words_in_sentence('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefg'


def test_c10_r1():
    # [R1/fronteira] Palavra de comprimento 9 (não primo) não deve ser incluída
    r = words_in_sentence('abcdefghi')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/fronteira] Palavra de comprimento 11 (primo) deve ser incluída
    r = words_in_sentence('abcdefghijk')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijk'


def test_c12_r1():
    # [R1/normal] Entrada de uma única palavra de comprimento primo: retorna a própria palavra
    r = words_in_sentence('hello')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c13_r1():
    # [R1/normal] Entrada de uma única palavra de comprimento não primo: resultado vazio
    r = words_in_sentence('four')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/normal] Nenhuma palavra com comprimento primo: resultado vazio
    r = words_in_sentence('a bbbb cccccc')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/normal] Todas as palavras com comprimento primo: todas são mantidas
    r = words_in_sentence('ab abc abcde')
    assert type(r).__name__ == 'str'
    assert r == 'ab abc abcde'


def test_c16_r1():
    # [R1/normal] Ordem original das palavras deve ser preservada na saída
    r = words_in_sentence('zz yy xxx ww')
    assert type(r).__name__ == 'str'
    assert r == 'zz yy xxx ww'


def test_c17_r1():
    # [R1/normal] Palavras repetidas com comprimento primo devem aparecer todas, na ordem original
    r = words_in_sentence('ab ab cd ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab ab cd ab'


def test_c18_r1():
    # [R1/normal] Mistura de palavras primas e não primas em posições alternadas
    r = words_in_sentence('one two three four five')
    assert type(r).__name__ == 'str'
    assert r == 'one two three'


def test_c19_r1():
    # [R1/fronteira] Sentença no limite inferior de comprimento (1 caractere)
    r = words_in_sentence('x')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c21_r1():
    # [R1/invalida] Sentença vazia viola a restrição len(sentence) >= 1
    r = words_in_sentence('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c22_r1():
    # [R1/invalida] Sentença com caractere não alfabético (dígito) viola 'contains only letters'
    r = words_in_sentence('abc 123')
    assert type(r).__name__ == 'str'
    assert r == 'abc 123'


def test_c23_r1():
    # [R1/invalida] Sentença com mais de 100 caracteres viola a restrição de tamanho
    r = words_in_sentence('abcde ' * 25)
    assert type(r).__name__ == 'str'
    assert r == 'abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde abcde'
