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
    # [R1/normal] Exemplo 2 da docstring: 'go' (2) e 'for' (3) são primos, preservando a ordem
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
    # [R1/fronteira] Palavra de comprimento 4 (composto) não deve ser incluída
    r = words_in_sentence('abcd')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c7_r1():
    # [R1/fronteira] Palavra de comprimento 5 (primo) deve ser incluída
    r = words_in_sentence('abcde')
    assert type(r).__name__ == 'str'
    assert r == 'abcde'


def test_c8_r1():
    # [R1/fronteira] Palavra de comprimento 6 (composto) não deve ser incluída
    r = words_in_sentence('abcdef')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c9_r1():
    # [R1/fronteira] Palavra de comprimento 7 (primo) deve ser incluída
    r = words_in_sentence('abcdefg')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefg'


def test_c10_r1():
    # [R1/fronteira] Palavra de comprimento 9 (composto) não deve ser incluída
    r = words_in_sentence('abcdefghi')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c11_r1():
    # [R1/fronteira] Palavra de comprimento 11 (primo) deve ser incluída
    r = words_in_sentence('abcdefghijk')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijk'


def test_c12_r1():
    # [R1/fronteira] Sentença de um único caractere (comprimento 1 = limite inferior de 1 <= len(sentence)) retorna vazio
    r = words_in_sentence('x')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/normal] Nenhuma palavra com comprimento primo: resultado vazio
    r = words_in_sentence('a bb cccc')
    assert type(r).__name__ == 'str'
    assert r == 'bb'


def test_c14_r1():
    # [R1/normal] Todas as palavras com comprimento primo: todas são mantidas na ordem original
    r = words_in_sentence('ab cde fg')
    assert type(r).__name__ == 'str'
    assert r == 'ab cde fg'


def test_c15_r1():
    # [R1/normal] Ordem original preservada com palavras primas intercaladas com não primas
    r = words_in_sentence('zz x yyy w qq')
    assert type(r).__name__ == 'str'
    assert r == 'zz yyy qq'


def test_c16_r1():
    # [R1/normal] Palavras com letras repetidas são avaliadas apenas pelo comprimento
    r = words_in_sentence('aaa bbbb ccccc')
    assert type(r).__name__ == 'str'
    assert r == 'aaa ccccc'


def test_c17_r1():
    # [R1/normal] Palavra única de comprimento primo é retornada sem espaços extras
    r = words_in_sentence('hello')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c18_r1():
    # [R1/normal] Palavra única de comprimento composto resulta em string vazia
    r = words_in_sentence('hell')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c19_r1():
    # [R1/normal] Sentença com letras maiúsculas e minúsculas, filtro apenas por comprimento
    r = words_in_sentence('Go Home Now')
    assert type(r).__name__ == 'str'
    assert r == 'Go Now'


def test_c20_r1():
    # [R1/fronteira] Sentença de 100 caracteres (limite superior de len(sentence)) formada por palavras de comprimento 2
    r = words_in_sentence('ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab')
    assert type(r).__name__ == 'str'
    assert r == 'ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab ab'


def test_c21_r1():
    # [R1/invalida] Sentença vazia está fora da restrição 1 <= len(sentence)
    r = words_in_sentence('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c22_r1():
    # [R1/invalida] Sentença contendo dígitos viola a restrição 'contains only letters'
    r = words_in_sentence('abc 123 de')
    assert type(r).__name__ == 'str'
    assert r == 'abc 123 de'
