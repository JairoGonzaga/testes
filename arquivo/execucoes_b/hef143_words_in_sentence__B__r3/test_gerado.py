"""Testes gerados pela condição B (agente) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: 'This' (4), 'is' (2), 'a' (1), 'test' (4); apenas 'is' tem comprimento primo
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 'lets' (4), 'go' (2), 'for' (3), 'swimming' (8); 'go' e 'for' têm comprimento primo e mantêm a ordem original
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/normal] Palavra de comprimento 2 (menor primo) deve ser incluída
    assert words_in_sentence('ab') == 'ab'


def test_c4_r1():
    # [R1/fronteira] Palavra de comprimento 1 (não é primo) deve ser excluída, resultando em string vazia
    assert words_in_sentence('a') == ''


def test_c5_r1():
    # [R1/normal] Palavras de comprimentos 4, 6, 8, 9 (não primos) são todas excluídas
    assert words_in_sentence('abcd abcdef abcdefgh abcdefghi') == ''


def test_c6_r1():
    # [R1/normal] Palavras de comprimentos primos 2, 3, 5, 7 são todas mantidas na ordem original
    assert words_in_sentence('ab abc abcde abcdefg') == 'ab abc abcde abcdefg'


def test_c7_r1():
    # [R1/fronteira] Sentença de uma única palavra com comprimento primo é retornada sem alteração
    assert words_in_sentence('hello') == 'hello'


def test_c8_r1():
    # [R1/fronteira] Sentença de uma única palavra com comprimento não primo resulta em string vazia
    assert words_in_sentence('test') == ''


def test_c9_r1():
    # [R1/normal] Ordem das palavras é preservada mesmo quando a ordem de comprimentos não é crescente
    assert words_in_sentence('abc ab abc') == 'abc ab abc'


def test_c10_r1():
    # [R1/normal] Palavras com letras maiúsculas e minúsculas são tratadas da mesma forma, pelo comprimento
    assert words_in_sentence('Hello WORLD Hi') == 'Hello WORLD Hi'


def test_c11_r1():
    # [R1/fronteira] Sentença com comprimento total próximo ao limite superior (100 caracteres) processa corretamente
    assert words_in_sentence('ab abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghij') == 'ab'


def test_c12_r1():
    # [R1/fronteira] Sentença de comprimento 1 (limite inferior do tamanho) que é letra única retorna string vazia
    assert words_in_sentence('x') == ''
