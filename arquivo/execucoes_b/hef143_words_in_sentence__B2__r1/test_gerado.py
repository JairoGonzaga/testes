"""Testes gerados pela condição B2 (agente v2) para hef143_words_in_sentence."""

import math

import pytest

from alvo import words_in_sentence


def test_c1_r1():
    # [R1/normal] Exemplo 1 da especificação: 'This is a test' -> apenas 'is' (comprimento 2 é primo; 'This' 4, 'a' 1, 'test' 4 não são primos)
    assert words_in_sentence('This is a test') == 'is'


def test_c2_r1():
    # [R1/normal] Exemplo 2 da especificação: 'lets go for swimming' -> 'go for' (comprimentos 3, 2 e 3 são primos; 'lets' 4 e 'swimming' 8 não)
    assert words_in_sentence('lets go for swimming') == 'go for'


def test_c3_r1():
    # [R1/normal] Uma única palavra de comprimento primo (3) é devolvida sem espaços extras
    assert words_in_sentence('cat') == 'cat'


def test_c4_r1():
    # [R1/normal] Uma única palavra de comprimento não primo (4) resulta em string vazia
    assert words_in_sentence('test') == ''


def test_c5_r1():
    # [R1/normal] Nenhuma palavra com comprimento primo: todos os comprimentos são 1, 4, 6 ou 8 -> string vazia
    assert words_in_sentence('a test hello world') == ''


def test_c6_r1():
    # [R1/normal] Todas as palavras com comprimento primo são mantidas na ordem original
    assert words_in_sentence('ab cde fg hij') == 'ab cde fg hij'


def test_c7_r1():
    # [R1/normal] A ordem original das palavras é preservada mesmo quando a palavra mais longa vem primeiro
    assert words_in_sentence('abcdefg xy abc') == 'abcdefg xy abc'


def test_c8_r1():
    # [R1/normal] Palavras repetidas são mantidas quando possuem comprimento primo
    assert words_in_sentence('ab ab xyz ab') == 'ab ab xyz ab'


def test_c9_r1():
    # [R1/normal] Mistura de palavras primas e não primas no início, meio e fim da frase
    assert words_in_sentence('abcd ef ghijk lmnop qr') == 'ef ghijk qr'


def test_c10_r1():
    # [R1/normal] Comprimento 5 (primo) é aceito; palavras de comprimento 4 e 6 são descartadas
    assert words_in_sentence('abcde abcd abcdef') == 'abcde'


def test_c11_r1():
    # [R1/normal] Comprimento 7 (primo) é aceito; comprimento 9 (composto) é descartado
    assert words_in_sentence('abcdefg abcdefghi') == 'abcdefg'


def test_c12_r1():
    # [R1/normal] Comprimento 11 (primo) é aceito; comprimento 10 é descartado
    assert words_in_sentence('abcdefghijk abcdefghij') == 'abcdefghijk'


def test_c13_r1():
    # [R1/normal] Comprimento 13 (primo) é aceito
    assert words_in_sentence('abcdefghijklm') == 'abcdefghijklm'


def test_c14_r1():
    # [R1/fronteira] Limite inferior: comprimento 1 não é primo e a palavra deve ser descartada
    assert words_in_sentence('a') == ''


def test_c15_r1():
    # [R1/fronteira] Menor primo (2) é aceito, dos dois lados do limite com o comprimento 1
    assert words_in_sentence('a ab') == 'ab'


def test_c16_r1():
    # [R1/fronteira] Entrada de tamanho máximo (100 caracteres): palavra prima de comprimento 97 seguida de ' b' (comprimento 1, descartada)
    assert words_in_sentence('a' * 97 + ' b') == 'a' * 97


def test_c17_r1():
    # [R1/fronteira] Entrada de 100 caracteres com uma única palavra de comprimento 100 (composto) -> string vazia
    assert words_in_sentence('a' * 100) == ''


def test_c18_r1():
    # [R1/fronteira] Entrada de tamanho mínimo: uma única letra, comprimento 1, resulta em string vazia
    assert words_in_sentence('x') == ''


def test_c19_r1():
    # [R1/normal] Letras maiúsculas e minúsculas são tratadas igualmente na contagem de comprimento
    assert words_in_sentence('ABC def GHIJ') == 'ABC def'


def test_c20_r1():
    # [R1/normal] Palavras de comprimento 2 consecutivas são todas mantidas, separadas por um espaço
    assert words_in_sentence('ab cd ef gh') == 'ab cd ef gh'


def test_c21_r1():
    # [R1/normal] Palavra de comprimento primo grande (23) é aceita
    assert words_in_sentence('abcdefghijklmnopqrstuvw') == 'abcdefghijklmnopqrstuvw'


def test_c22_r1():
    # [R1/normal] Palavras de comprimento 1 intercaladas com palavras primas são descartadas e a ordem é mantida
    assert words_in_sentence('a bb c ddd e fff') == 'bb ddd fff'
