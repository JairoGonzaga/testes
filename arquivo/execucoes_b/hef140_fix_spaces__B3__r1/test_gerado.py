"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef140_fix_spaces."""

import math

import pytest

from alvo import fix_spaces


def test_c1_r1():
    # [R1/normal] String sem espaços é retornada inalterada
    r = fix_spaces('Example')
    assert type(r).__name__ == 'str'
    assert r == 'Example'


def test_c2_r1():
    # [R1/normal] Um único espaço interno é substituído por underscore
    r = fix_spaces('Example 1')
    assert type(r).__name__ == 'str'
    assert r == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço inicial único vira underscore
    r = fix_spaces(' Example 2')
    assert type(r).__name__ == 'str'
    assert r == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos (mais de 2) viram hífen
    r = fix_spaces(' Example   3')
    assert type(r).__name__ == 'str'
    assert r == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] String vazia retorna string vazia
    r = fix_spaces('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c6_r1():
    # [R1/fronteira] Apenas um espaço vira underscore
    r = fix_spaces(' ')
    assert type(r).__name__ == 'str'
    assert r == '_'


def test_c7_r1():
    # [R1/fronteira] Exatamente dois espaços consecutivos (limite inferior, não mais que 2) viram dois underscores
    r = fix_spaces('a  b')
    assert type(r).__name__ == 'str'
    assert r == 'a__b'


def test_c8_r1():
    # [R1/fronteira] Exatamente três espaços consecutivos (limite de 'mais de 2') viram hífen
    r = fix_spaces('a   b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c9_r1():
    # [R1/fronteira] Dois espaços isolados separados por letra viram underscores individuais
    r = fix_spaces('a b c')
    assert type(r).__name__ == 'str'
    assert r == 'a_b_c'


def test_c10_r1():
    # [R1/normal] Quatro espaços consecutivos viram um único hífen
    r = fix_spaces('a    b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c11_r1():
    # [R1/normal] Espaços no final da string (um e três) são tratados por seu tamanho
    r = fix_spaces('end  ')
    assert type(r).__name__ == 'str'
    assert r == 'end__'


def test_c12_r1():
    # [R1/normal] Espaços no final com três consecutivos viram hífen
    r = fix_spaces('end   ')
    assert type(r).__name__ == 'str'
    assert r == 'end-'


def test_c13_r1():
    # [R1/normal] Mistura de grupos de tamanhos diferentes em uma mesma string
    r = fix_spaces('a b  c   d')
    assert type(r).__name__ == 'str'
    assert r == 'a_b__c-d'


def test_c14_r1():
    # [R1/normal] Somente espaços em sequência longa (cinco) viram hífen
    r = fix_spaces('     ')
    assert type(r).__name__ == 'str'
    assert r == '-'


def test_c15_r1():
    # [R1/normal] Somente dois espaços viram dois underscores
    r = fix_spaces('  ')
    assert type(r).__name__ == 'str'
    assert r == '__'


def test_c16_r1():
    # [R1/normal] Somente três espaços viram um hífen
    r = fix_spaces('   ')
    assert type(r).__name__ == 'str'
    assert r == '-'


def test_c17_r1():
    # [R1/normal] Espaço isolado após letra e antes de dígito vira underscore
    r = fix_spaces('Example 1 2')
    assert type(r).__name__ == 'str'
    assert r == 'Example_1_2'


def test_c18_r1():
    # [R1/normal] Vários grupos de espaços longos intercalados com palavras
    r = fix_spaces('x    y    z')
    assert type(r).__name__ == 'str'
    assert r == 'x-y-z'


def test_c19_r1():
    # [R1/normal] Caractere de tabulação não é espaço e permanece inalterado
    r = fix_spaces('a\tb')
    assert type(r).__name__ == 'str'
    assert r == 'a\tb'


def test_c20_r1():
    # [R1/normal] Underscore já existente permanece inalterado e espaços são convertidos
    r = fix_spaces('a_b c')
    assert type(r).__name__ == 'str'
    assert r == 'a_b_c'


def test_c21_r1():
    # [R1/normal] Hífen já existente permanece inalterado e espaço simples vira underscore
    r = fix_spaces('a-b c')
    assert type(r).__name__ == 'str'
    assert r == 'a-b_c'


def test_c22_r1():
    # [R1/normal] Espaço isolado após caractere especial
    r = fix_spaces('!! ok')
    assert type(r).__name__ == 'str'
    assert r == '!!_ok'
