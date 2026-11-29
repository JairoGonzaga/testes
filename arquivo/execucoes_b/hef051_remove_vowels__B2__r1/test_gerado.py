"""Testes gerados pela condição B2 (agente v2) para hef051_remove_vowels."""

import math

import pytest

from alvo import remove_vowels


def test_c1_r1():
    # [R1/normal] String vazia retorna string vazia
    assert remove_vowels('') == ''


def test_c2_r1():
    # [R1/normal] Remove vogais minúsculas de 'abcdef' e preserva consoantes
    assert remove_vowels('abcdef') == 'bcdf'


def test_c3_r1():
    # [R1/normal] Remove vogais em string com quebra de linha, preservando a quebra
    assert remove_vowels('abcdef\nghijklm') == 'bcdf\nghjklm'


def test_c4_r1():
    # [R1/normal] String composta só de vogais minúsculas resulta em string vazia
    assert remove_vowels('aaaaa') == ''


def test_c5_r1():
    # [R1/normal] Remove vogais maiúsculas e minúsculas, mantendo a consoante maiúscula
    assert remove_vowels('aaBAA') == 'B'


def test_c6_r1():
    # [R1/normal] String sem vogais é retornada inalterada
    assert remove_vowels('zbcd') == 'zbcd'


def test_c7_r1():
    # [R1/normal] Remove todas as vogais minúsculas (a, e, i, o, u) de uma palavra
    assert remove_vowels('aeiou') == ''


def test_c8_r1():
    # [R1/normal] Remove todas as vogais maiúsculas (A, E, I, O, U)
    assert remove_vowels('AEIOU') == ''


def test_c9_r1():
    # [R1/normal] Remove vogais maiúsculas e minúsculas misturadas
    assert remove_vowels('AbEcIdOfUg') == 'bcdfg'


def test_c10_r1():
    # [R1/normal] Preserva a ordem original das consoantes restantes
    assert remove_vowels('programacao') == 'prgrmcc'


def test_c11_r1():
    # [R1/normal] Preserva espaços e pontuação ao remover vogais
    assert remove_vowels('Ola, mundo!') == 'L, mnd!'


def test_c12_r1():
    # [R1/normal] Preserva dígitos ao remover vogais
    assert remove_vowels('a1e2i3o4u5') == '12345'


def test_c13_r1():
    # [R1/normal] Preserva caracteres de tabulação e quebras de linha múltiplas
    assert remove_vowels('ab\n\tcd\nef') == 'b\n\tcd\nf'


def test_c14_r1():
    # [R1/normal] Entrada de um único caractere consoante é retornada inalterada
    assert remove_vowels('b') == 'b'


def test_c15_r1():
    # [R1/fronteira] Entrada de um único caractere vogal minúscula resulta em string vazia
    assert remove_vowels('a') == ''


def test_c16_r1():
    # [R1/fronteira] Entrada de um único caractere vogal maiúscula resulta em string vazia
    assert remove_vowels('E') == ''


def test_c17_r1():
    # [R1/fronteira] Entrada de um único caractere consoante maiúscula é retornada inalterada
    assert remove_vowels('Z') == 'Z'


def test_c18_r1():
    # [R1/normal] Caracteres não-ASCII que não são vogais latinas básicas são preservados
    assert remove_vowels('xyz ção') == 'xyz ç'


def test_c19_r1():
    # [R1/normal] Vogais repetidas entre consoantes são todas removidas
    assert remove_vowels('bababa') == 'bbb'


def test_c20_r1():
    # [R1/normal] Mistura de vogais, consoantes e espaços no início e fim
    assert remove_vowels('  hello world  ') == '  hll wrld  '
