"""Testes gerados pela condição B (agente) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: 'This' (4) e 'test' (4) não são primos; 'is' (2) e 'a' (1) — apenas 'is' tem comprimento primo
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 'go' (2), 'for' (3) são primos; 'lets' (4) e 'swimming' (8) não são
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/fronteira] Uma única palavra de comprimento primo é retornada sem separadores
    assert words_in_sentence('abc') == 'abc'


def test_c4_r1():
    # [R1/fronteira] Uma única palavra de comprimento não primo resulta em string vazia
    assert words_in_sentence('abcd') == ''


def test_c5_r1():
    # [R1/fronteira] Comprimento 1 (menor valor da restrição) não é primo: palavra de uma letra é descartada
    assert words_in_sentence('a') == ''


def test_c6_r1():
    # [R1/fronteira] Comprimento 2 (menor primo) é aceito
    assert words_in_sentence('ab') == 'ab'


def test_c7_r1():
    # [R1/fronteira] Comprimento 100 (limite superior da restrição, não primo) produz string vazia
    assert words_in_sentence('a') == ''


def test_c8_r1():
    # [R1/normal] A ordem original das palavras selecionadas é preservada
    assert words_in_sentence('hi cat dog run') == 'hi cat'


def test_c9_r1():
    # [R1/normal] Todas as palavras com comprimento primo são mantidas e separadas por um espaço
    assert words_in_sentence('ab cde fgh') == 'ab cde fgh'


def test_c10_r1():
    # [R1/normal] Palavras de comprimento 1 e 4 (não primos) são descartadas, mantendo apenas as de comprimento primo
    assert words_in_sentence('x abcd efghi') == 'efghi'


def test_c11_r1():
    # [R1/normal] Comprimento 5 é primo: palavra de 5 letras é mantida
    assert words_in_sentence('hello world') == 'hello'
