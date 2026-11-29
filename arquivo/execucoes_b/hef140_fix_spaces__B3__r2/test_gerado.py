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
    # [R1/normal] Três espaços consecutivos viram hífen (mais de 2 consecutivos)
    r = fix_spaces(' Example   3')
    assert type(r).__name__ == 'str'
    assert r == '_Example-3'


def test_c5_r1():
    # [R1/fronteira] String vazia não contém espaços e deve permanecer vazia
    r = fix_spaces('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c6_r1():
    # [R1/fronteira] String composta apenas por um espaço
    r = fix_spaces(' ')
    assert type(r).__name__ == 'str'
    assert r == '_'


def test_c7_r1():
    # [R1/fronteira] Exatamente dois espaços consecutivos (limite inferior: não mais que 2) devem virar dois underscores
    r = fix_spaces('a  b')
    assert type(r).__name__ == 'str'
    assert r == 'a__b'


def test_c8_r1():
    # [R1/fronteira] Exatamente três espaços consecutivos (limite superior: mais de 2) devem virar hífen
    r = fix_spaces('a   b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c9_r1():
    # [R1/fronteira] Dois espaços consecutivos no início da string
    r = fix_spaces('  abc')
    assert type(r).__name__ == 'str'
    assert r == '__abc'


def test_c10_r1():
    # [R1/fronteira] Três espaços consecutivos no início da string
    r = fix_spaces('   abc')
    assert type(r).__name__ == 'str'
    assert r == '-abc'


def test_c11_r1():
    # [R1/fronteira] Dois espaços consecutivos no final da string
    r = fix_spaces('abc  ')
    assert type(r).__name__ == 'str'
    assert r == 'abc__'


def test_c12_r1():
    # [R1/fronteira] Três espaços consecutivos no final da string
    r = fix_spaces('abc   ')
    assert type(r).__name__ == 'str'
    assert r == 'abc-'


def test_c13_r1():
    # [R1/normal] Quatro espaços consecutivos viram hífen
    r = fix_spaces('a    b')
    assert type(r).__name__ == 'str'
    assert r == 'a-b'


def test_c14_r1():
    # [R1/normal] Vários grupos de espaços em uma mesma string, com grupos de tamanhos distintos
    r = fix_spaces('a b  c   d')
    assert type(r).__name__ == 'str'
    assert r == 'a_b__c-d'


def test_c15_r1():
    # [R1/normal] Vários espaços isolados (cada um sem vizinhos) viram underscores
    r = fix_spaces('a b c d')
    assert type(r).__name__ == 'str'
    assert r == 'a_b_c_d'


def test_c16_r1():
    # [R1/normal] Somente espaços consecutivos em quantidade acima do limite (cinco)
    r = fix_spaces('     ')
    assert type(r).__name__ == 'str'
    assert r == '-'


def test_c17_r1():
    # [R1/normal] Somente dois espaços consecutivos
    r = fix_spaces('  ')
    assert type(r).__name__ == 'str'
    assert r == '__'


def test_c18_r1():
    # [R1/normal] Caracteres não-espaço (letras, dígitos, pontuação) permanecem inalterados
    r = fix_spaces('a1-b_c!')
    assert type(r).__name__ == 'str'
    assert r == 'a1-b_c!'


def test_c19_r1():
    # [R1/normal] Tabulação não é espaço e não deve ser alterada
    r = fix_spaces('a\tb')
    assert type(r).__name__ == 'str'
    assert r == 'a\tb'


def test_c20_r1():
    # [R1/normal] Grupo de espaços de tamanho 2 seguido de grupo de tamanho 3 no mesmo texto
    r = fix_spaces('x  y   z')
    assert type(r).__name__ == 'str'
    assert r == 'x__y-z'
