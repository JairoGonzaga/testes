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
    # [R1/normal] Um único espaço no meio é substituído por underscore
    r = fix_spaces('Example 1')
    assert type(r).__name__ == 'str'
    assert r == 'Example_1'


def test_c3_r1():
    # [R1/normal] Espaço inicial único é substituído por underscore
    r = fix_spaces(' Example 2')
    assert type(r).__name__ == 'str'
    assert r == '_Example_2'


def test_c4_r1():
    # [R1/normal] Três espaços consecutivos viram um único hífen
    r = fix_spaces(' Example   3')
    assert type(r).__name__ == 'str'
    assert r == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] Dois espaços consecutivos (limite inferior, não mais de 2) viram dois underscores
    r = fix_spaces('a  b')
    assert type(r).__name__ == 'str'
    assert r == 'a__b'


def test_c6_r1():
    # [R1/fronteira] Três espaços consecutivos (limite de 'mais de 2') viram hífen
    r = fix_spaces('a   b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c7_r1():
    # [R1/fronteira] Quatro espaços consecutivos viram hífen
    r = fix_spaces('a    b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c8_r1():
    # [R1/normal] Dois espaços isolados (cada grupo de 1 espaço) viram underscores
    r = fix_spaces('a b c')
    assert type(r).__name__ == 'str'
    assert r == 'a_b_c'


def test_c9_r1():
    # [R1/normal] Espaços finais únicos viram underscore
    r = fix_spaces('abc ')
    assert type(r).__name__ == 'str'
    assert r == 'abc_'


def test_c10_r1():
    # [R1/normal] Espaços finais consecutivos (3) viram hífen
    r = fix_spaces('abc   ')
    assert type(r).__name__ == 'str'
    assert r == 'abc-'


def test_c11_r1():
    # [R1/normal] Mistura de grupo de 1 espaço e grupo de 3 espaços
    r = fix_spaces('a b   c')
    assert type(r).__name__ == 'str'
    assert r == 'a_b-c'


def test_c12_r1():
    # [R1/normal] Vários grupos de 3 espaços separados por letras
    r = fix_spaces('a   b   c')
    assert type(r).__name__ == 'str'
    assert r == 'a-b-c'


def test_c13_r1():
    # [R1/normal] Grupo de 2 espaços seguido de grupo de 1 espaço
    r = fix_spaces('a  b c')
    assert type(r).__name__ == 'str'
    assert r == 'a__b_c'


def test_c14_r1():
    # [R1/fronteira] String vazia retorna string vazia
    r = fix_spaces('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/fronteira] String de apenas um espaço vira underscore
    r = fix_spaces(' ')
    assert type(r).__name__ == 'str'
    assert r == '_'


def test_c16_r1():
    # [R1/fronteira] String de apenas dois espaços vira dois underscores
    r = fix_spaces('  ')
    assert type(r).__name__ == 'str'
    assert r == '__'


def test_c17_r1():
    # [R1/fronteira] String de apenas três espaços vira hífen
    r = fix_spaces('   ')
    assert type(r).__name__ == 'str'
    assert r == '-'


def test_c18_r1():
    # [R1/normal] Apenas letras sem espaço, letras maiúsculas e minúsculas preservadas
    r = fix_spaces('AbCd')
    assert type(r).__name__ == 'str'
    assert r == 'AbCd'


def test_c19_r1():
    # [R1/normal] Espaço inicial de grupo de 3 seguido de texto e espaço final único
    r = fix_spaces('   x ')
    assert type(r).__name__ == 'str'
    assert r == '-x_'


def test_c20_r1():
    # [R1/normal] Grupo de 5 espaços consecutivos vira hífen
    r = fix_spaces('x     y')
    assert type(r).__name__ == 'str'
    assert r == 'x-y'


def test_c21_r1():
    # [R1/normal] Dois grupos de 2 espaços separados por letra
    r = fix_spaces('a  b  c')
    assert type(r).__name__ == 'str'
    assert r == 'a__b__c'


def test_c22_r1():
    # [R1/normal] Números e espaços misturados com grupo de 1 espaço
    r = fix_spaces('1 2 3')
    assert type(r).__name__ == 'str'
    assert r == '1_2_3'


def test_c23_r1():
    # [R1/normal] Espaços somente no início (grupo de 2) e final (grupo de 1)
    r = fix_spaces('  ab ')
    assert type(r).__name__ == 'str'
    assert r == '__ab_'


def test_c24_r1():
    # [R1/normal] Caractere de tabulação não é espaço e é preservado
    r = fix_spaces('a\tb')
    assert type(r).__name__ == 'str'
    assert r == 'a\tb'
