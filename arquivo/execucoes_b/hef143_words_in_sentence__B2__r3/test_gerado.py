"""Testes gerados pela condição B2 (agente v2) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: apenas 'is' tem comprimento primo (2); 'This' (4), 'a' (1) e 'test' (4) são descartados
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 'go' (2) e 'for' (3) são primos; 'lets' (4) e 'swimming' (8) não
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/normal] Preserva a ordem original das palavras quando todas são primas
    assert words_in_sentence('ab abc abcde') == 'ab abc abcde'


def test_c4_r1():
    # [R1/normal] Nenhuma palavra tem comprimento primo, resultado deve ser string vazia
    assert words_in_sentence('a abcd abcdef') == ''


def test_c5_r1():
    # [R1/normal] Palavra única de comprimento primo é retornada sem separadores
    assert words_in_sentence('abc') == 'abc'


def test_c6_r1():
    # [R1/normal] Palavra única de comprimento não primo resulta em string vazia
    assert words_in_sentence('abcd') == ''


def test_c7_r1():
    # [R1/fronteira] Comprimento 1 não é primo: palavra de uma letra é descartada
    assert words_in_sentence('x') == ''


def test_c8_r1():
    # [R1/fronteira] Comprimento 2 é o menor primo: palavra de duas letras é mantida
    assert words_in_sentence('xy') == 'xy'


def test_c9_r1():
    # [R1/fronteira] Comprimento 3 é primo, comprimento 4 não é: mantém a de 3 e descarta a de 4
    assert words_in_sentence('abcd xyz') == 'xyz'


def test_c10_r1():
    # [R1/fronteira] Comprimento 5 é primo, 6 não é: mantém a de 5 e descarta a de 6
    assert words_in_sentence('abcdef abcde') == 'abcde'


def test_c11_r1():
    # [R1/fronteira] Comprimento 7 é primo e 8 não é; ambos os lados do limite
    assert words_in_sentence('abcdefgh abcdefg') == 'abcdefg'


def test_c12_r1():
    # [R1/fronteira] Comprimento 11 é primo, 9 e 10 não são
    assert words_in_sentence('abcdefghi abcdefghij abcdefghijk') == 'abcdefghijk'


def test_c13_r1():
    # [R1/normal] Comprimento 13 (primo) é mantido; 12 e 14 são descartados
    assert words_in_sentence('abcdefghijkl abcdefghijklm abcdefghijklmn') == 'abcdefghijklm'


def test_c14_r1():
    # [R1/normal] Mistura de palavras primas e não primas em várias posições preservando ordem
    assert words_in_sentence('one two three four five six seven') == 'two three five six seven'


def test_c15_r1():
    # [R1/normal] Palavras repetidas são mantidas quando seu comprimento é primo
    assert words_in_sentence('ab ab cd ef') == 'ab ab cd ef'


def test_c16_r1():
    # [R1/normal] Primeira e última palavras primas, meio descartado
    assert words_in_sentence('ab abcd xyz') == 'ab xyz'


def test_c17_r1():
    # [R1/normal] Letras maiúsculas e minúsculas são contadas igualmente pelo comprimento
    assert words_in_sentence('ABC defg HIJKL') == 'ABC HIJKL'


def test_c18_r1():
    # [R1/normal] Palavra longa de comprimento composto (não primo, 9) é descartada
    assert words_in_sentence('abcdefghi ab') == 'ab'


def test_c19_r1():
    # [R1/fronteira] Entrada de tamanho máximo (100 caracteres): palavra de 1 letra, espaço, 98 letras (98 não é primo), espaço; resultado vazio
    assert words_in_sentence('a' + ' ' + 'b'*98 + ' ') == ''


def test_c20_r1():
    # [R1/fronteira] Entrada de tamanho próximo ao máximo com uma única palavra de 97 letras (97 é primo)
    assert words_in_sentence('a'*97) == 'a'*97


def test_c21_r1():
    # [R1/normal] Palavra de 1 letra intercalada entre palavras primas é descartada sem afetar as demais
    assert words_in_sentence('ab a cde') == 'ab cde'
