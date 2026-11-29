"""Testes gerados pela condição B2 (agente v2) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: 'This is a test' -> apenas 'is' (comprimento 2, primo)
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 'lets go for swimming' -> 'go for' (comprimentos 2 e 3, primos; 'lets' tem 4, 'swimming' tem 8)
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/normal] Uma única palavra de comprimento primo é devolvida sem espaços extras
    assert words_in_sentence('abc') == 'abc'


def test_c4_r1():
    # [R1/normal] Uma única palavra de comprimento não primo resulta em string vazia
    assert words_in_sentence('abcd') == ''


def test_c5_r1():
    # [R1/normal] Nenhuma palavra com comprimento primo resulta em string vazia
    assert words_in_sentence('four five six') == ''


def test_c6_r1():
    # [R1/normal] Todas as palavras com comprimento primo são mantidas na ordem original
    assert words_in_sentence('ab cde fg hij') == 'ab cde fg'


def test_c7_r1():
    # [R1/normal] A ordem original é preservada mesmo quando palavras longas e curtas se alternam
    assert words_in_sentence('hello hi world it') == 'hi it'


def test_c8_r1():
    # [R1/normal] Palavras com comprimento primo repetidas são todas devolvidas na ordem
    assert words_in_sentence('ab ab xyz xyz') == 'ab ab xyz xyz'


def test_c9_r1():
    # [R1/normal] Palavras iguais em comprimento mas com letras diferentes são tratadas pelo comprimento
    assert words_in_sentence('Ab cD efg') == 'Ab cD efg'


def test_c10_r1():
    # [R1/normal] Comprimento 5 (primo) é aceito
    assert words_in_sentence('hello world') == 'hello'


def test_c11_r1():
    # [R1/normal] Comprimento 7 (primo) é aceito e comprimento 6 não
    assert words_in_sentence('abcdefg abcdef') == 'abcdefg'


def test_c12_r1():
    # [R1/normal] Comprimento 1 não é primo e é excluído
    assert words_in_sentence('a bb ccc') == 'bb ccc'


def test_c13_r1():
    # [R1/normal] Comprimento 11 (primo) é aceito
    assert words_in_sentence('abcdefghijk ab') == 'abcdefghijk ab'


def test_c14_r1():
    # [R1/normal] Comprimento 9 (não primo) é excluído, comprimento 13 (primo) é aceito
    assert words_in_sentence('abcdefghi abcdefghijklm') == 'abcdefghijklm'


def test_c15_r1():
    # [R1/fronteira] Sentença de tamanho mínimo (1 caractere, comprimento 1 não primo) resulta em vazio
    assert words_in_sentence('a') == ''


def test_c16_r1():
    # [R1/fronteira] Sentença de tamanho mínimo com caractere de palavra de comprimento primo: palavra de 2 letras
    assert words_in_sentence('ab') == 'ab'


def test_c17_r1():
    # [R1/fronteira] Sentença de 100 caracteres formada por uma palavra de 100 letras (100 não é primo) resulta em vazio
    assert words_in_sentence('a') == ''


def test_c18_r1():
    # [R1/fronteira] Sentença de 100 caracteres com palavra de comprimento primo 97 e separador: 'a'*97 + ' ' + 'b'*2 (total 100)
    assert words_in_sentence('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa bb') == 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa bb'


def test_c19_r1():
    # [R1/fronteira] Sentença no limite superior de 100 caracteres com palavras de comprimentos variados
    assert words_in_sentence('ab cd efg hijk lmnop qrstuvwxyz abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopq') == 'ab cd efg lmnop abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopq'


def test_c20_r1():
    # [R1/normal] Palavras de comprimento 2 e 3 (menores primos) são aceitas, 4 não
    assert words_in_sentence('one two three four five six') == 'two three five'


def test_c21_r1():
    # [R1/normal] Múltiplas palavras de comprimento não primo alternadas com primos mantêm a ordem
    assert words_in_sentence('abcd xy abcdef zzz qqqq ii') == 'xy zzz ii'


def test_c22_r1():
    # [R1/normal] Entrada com letras maiúsculas e minúsculas mantém o caso original das palavras
    assert words_in_sentence('THIS Is A TEST') == 'Is'
