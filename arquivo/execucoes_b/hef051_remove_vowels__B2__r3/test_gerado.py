"""Testes gerados pela condição B2 (agente v2) para hef051_remove_vowels."""

import math

import pytest

from alvo import remove_vowels


def test_c1_r1():
    # [R1/normal] string vazia retorna string vazia
    assert remove_vowels('') == ''


def test_c2_r1():
    # [R1/normal] remove vogais minúsculas de 'abcdef'
    assert remove_vowels('abcdef') == 'bcdf'


def test_c3_r1():
    # [R1/normal] string composta apenas de vogais resulta em string vazia
    assert remove_vowels('aaaaa') == ''


def test_c4_r1():
    # [R1/normal] vogais maiúsculas e minúsculas são removidas, consoantes maiúsculas são preservadas
    assert remove_vowels('aaBAA') == 'B'


def test_c5_r1():
    # [R1/normal] string sem vogais é retornada inalterada
    assert remove_vowels('zbcd') == 'zbcd'


def test_c6_r1():
    # [R1/normal] quebra de linha é preservada e vogais são removidas de ambos os lados
    assert remove_vowels('abcdef\nghijklm') == 'bcdf\nghjklm'


def test_c7_r1():
    # [R1/normal] string com somente consoantes maiúsculas permanece inalterada
    assert remove_vowels('BCDFG') == 'BCDFG'


def test_c8_r1():
    # [R1/normal] somente vogais maiúsculas são removidas
    assert remove_vowels('AEIOU') == ''


def test_c9_r1():
    # [R1/normal] vogais minúsculas isoladas são removidas
    assert remove_vowels('aeiou') == ''


def test_c10_r1():
    # [R1/normal] vogais intercaladas com consoantes são removidas mantendo a ordem das consoantes
    assert remove_vowels('banana') == 'bnn'


def test_c11_r1():
    # [R1/normal] espaços e pontuação não são vogais e são preservados
    assert remove_vowels('Olá, mundo!') == 'l, mnd!'


def test_c12_r1():
    # [R1/normal] dígitos e símbolos são preservados, apenas vogais são removidas
    assert remove_vowels('a1e2i3o4u5') == '12345'


def test_c13_r1():
    # [R1/normal] letra 'y' não é vogal segundo a regra e é preservada
    assert remove_vowels('yes') == 'ys'


def test_c14_r1():
    # [R1/normal] string de uma única vogal minúscula resulta em vazio
    assert remove_vowels('a') == ''


def test_c15_r1():
    # [R1/normal] string de uma única consoante é retornada inalterada
    assert remove_vowels('b') == 'b'


def test_c16_r1():
    # [R1/normal] string de uma única vogal maiúscula resulta em vazio
    assert remove_vowels('E') == ''


def test_c17_r1():
    # [R1/normal] múltiplas quebras de linha e vogais em linhas diferentes são tratadas corretamente
    assert remove_vowels('ae\nio\nxyz') == '\n\nxyz'


def test_c18_r1():
    # [R1/normal] vogais no início e no fim da string são removidas
    assert remove_vowels('aBc e') == 'Bc '


def test_c19_r1():
    # [R1/normal] vogais acentuadas não são listadas como vogais e são preservadas
    assert remove_vowels('áé') == 'áé'


def test_c20_r1():
    # [R1/normal] string longa mista com vogais em posições variadas
    assert remove_vowels('Programação em Python') == 'Prgrmção m Pythn'
