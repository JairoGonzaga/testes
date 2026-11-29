"""Testes gerados pela condição B (agente) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: 'This is a test' -> apenas 'is' (comprimento 2, primo)
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: palavras de comprimento primo mantendo a ordem original
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/fronteira] Uma única palavra de comprimento 1 (não é primo) deve resultar em string vazia
    assert words_in_sentence('a') == ''


def test_c4_r1():
    # [R1/fronteira] Uma única palavra de comprimento 2 (menor primo) deve ser retornada inalterada
    assert words_in_sentence('ab') == 'ab'


def test_c5_r1():
    # [R1/normal] Palavra de comprimento 4 (composto) é descartada; comprimento 3 (primo) é mantido
    assert words_in_sentence('abcd efg') == 'efg'


def test_c6_r1():
    # [R1/normal] Todas as palavras com comprimento composto (1, 4, 6) resultam em string vazia
    assert words_in_sentence('a abcd abcdef') == ''


def test_c7_r1():
    # [R1/normal] Todas as palavras com comprimento primo são mantidas na ordem original
    assert words_in_sentence('ab abc abcde') == 'ab abc abcde'


def test_c8_r1():
    # [R1/normal] Preserva a ordem original das palavras filtradas, mesmo que comprimentos não estejam em ordem crescente
    assert words_in_sentence('abcde ab abc') == 'abcde ab abc'


def test_c9_r1():
    # [R1/fronteira] Sentença de comprimento máximo (100 caracteres) composta por palavra de 97 letras (primo) e palavra de 2 letras (primo) separadas por espaço: deve ser retornada inalterada
    assert words_in_sentence('a' * 97 + ' ' + 'b' * 2) == 'a' * 97 + ' ' + 'b' * 2


def test_c10_r1():
    # [R1/normal] Sentença com palavras de comprimento primo e composto intercaladas; apenas as primas permanecem na ordem original
    assert words_in_sentence('hello world is a good day') == 'is'
