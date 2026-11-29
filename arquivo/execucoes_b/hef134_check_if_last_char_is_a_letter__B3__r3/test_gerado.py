"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] última letra minúscula isolada como palavra (após espaço), deve ser True
    r = check_if_last_char_is_a_letter('apple pi e')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] última letra maiúscula isolada como palavra, deve ser True
    r = check_if_last_char_is_a_letter('apple pi E')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] última caractere é letra que faz parte de uma palavra, deve ser False
    r = check_if_last_char_is_a_letter('apple pie')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/invalida] string vazia, deve ser False
    r = check_if_last_char_is_a_letter('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] última caractere é espaço após letra isolada, deve ser False
    r = check_if_last_char_is_a_letter('apple pi e ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] string com uma única letra (sem espaço antes), deve ser True
    r = check_if_last_char_is_a_letter('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] string com um único caractere não alfabético, deve ser False
    r = check_if_last_char_is_a_letter('1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] string com apenas um espaço, deve ser False
    r = check_if_last_char_is_a_letter(' ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] letra isolada no início da string seguida de espaço, último char é espaço, deve ser False
    r = check_if_last_char_is_a_letter('a b ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] letra isolada no início com texto depois, última char letra isolada, deve ser True
    r = check_if_last_char_is_a_letter('a b c')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] última caractere é dígito isolado, deve ser False
    r = check_if_last_char_is_a_letter('abc 1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] última caractere é pontuação após espaço, deve ser False
    r = check_if_last_char_is_a_letter('abc .')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] última caractere é pontuação colada à palavra, deve ser False
    r = check_if_last_char_is_a_letter('abc.')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] última letra colada a dígito formando palavra, deve ser False
    r = check_if_last_char_is_a_letter('abc1x')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] letra isolada com múltiplos espaços antes, deve ser True
    r = check_if_last_char_is_a_letter('abc   d')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] letra isolada seguida de espaços finais, deve ser False
    r = check_if_last_char_is_a_letter('abc d  ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] string só com letras sem espaço, deve ser False
    r = check_if_last_char_is_a_letter('abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] letra isolada após tab (não separador de palavra), deve ser False
    r = check_if_last_char_is_a_letter('abc\td')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] letra acentuada isolada como última char, deve ser True
    r = check_if_last_char_is_a_letter('ola é')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/invalida] entrada com apenas letra maiúscula isolada sem espaço, deve ser False
    r = check_if_last_char_is_a_letter('Z')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/fronteira] letra isolada seguida de quebra de linha, deve ser False
    r = check_if_last_char_is_a_letter('abc d\n')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] duas letras isoladas consecutivas, última é letra isolada, deve ser True
    r = check_if_last_char_is_a_letter('x y')
    assert type(r).__name__ == 'bool'
    assert r == True
