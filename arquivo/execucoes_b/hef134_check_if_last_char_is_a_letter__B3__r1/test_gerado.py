"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última letra isolada como palavra separada por espaço (caso de True da docstring)
    r = check_if_last_char_is_a_letter('apple pi e')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Última caractere é letra que faz parte de uma palavra maior (False)
    r = check_if_last_char_is_a_letter('apple pie')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] Espaço após a última letra isolada: o último caractere não é letra (False)
    r = check_if_last_char_is_a_letter('apple pi e ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/invalida] String vazia (False)
    r = check_if_last_char_is_a_letter('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] String com apenas uma letra: ela é a última e forma uma palavra isolada (True)
    r = check_if_last_char_is_a_letter('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/normal] String com apenas um espaço: último caractere não é letra (False)
    r = check_if_last_char_is_a_letter(' ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Último caractere é dígito, não letra (False)
    r = check_if_last_char_is_a_letter('a b 1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Último caractere é pontuação, não letra (False)
    r = check_if_last_char_is_a_letter('a b c.')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Letra maiúscula isolada no fim (True)
    r = check_if_last_char_is_a_letter('hello Z')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Letra minúscula isolada no fim com várias palavras antes (True)
    r = check_if_last_char_is_a_letter('x y z w')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Última palavra de duas letras, último caractere faz parte de palavra (False)
    r = check_if_last_char_is_a_letter('ab c de')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Duas letras isoladas separadas por espaço; a última é isolada (True)
    r = check_if_last_char_is_a_letter('a b')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/normal] Dois espaços após a letra isolada no fim (False)
    r = check_if_last_char_is_a_letter('a b  ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Caractere especial no fim após letra isolada (False)
    r = check_if_last_char_is_a_letter('a b !')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Letra isolada no início seguida de espaço e letra final isolada (True)
    r = check_if_last_char_is_a_letter('q r')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Palavra de uma letra precedida de palavra longa (True)
    r = check_if_last_char_is_a_letter('word x')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Última letra colada à palavra anterior sem espaço (False)
    r = check_if_last_char_is_a_letter('ax')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] Tabulação no fim após letra isolada: não é letra (False)
    r = check_if_last_char_is_a_letter('a b\t')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Letra acentuada isolada no fim (True)
    r = check_if_last_char_is_a_letter('oi é')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Letra isolada após várias palavras com espaços múltiplos entre elas (True)
    r = check_if_last_char_is_a_letter('one  two   a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Espaços apenas antes de letra isolada no fim (True)
    r = check_if_last_char_is_a_letter('   z')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Letra final precedida de hífen sem espaço, formando uma palavra (False)
    r = check_if_last_char_is_a_letter('ab-c')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] Sequência de letras sem espaços (False)
    r = check_if_last_char_is_a_letter('abc')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c24_r1():
    # [R1/fronteira] Quebra de linha no fim após letra isolada (False)
    r = check_if_last_char_is_a_letter('a b\n')
    assert type(r).__name__ == 'bool'
    assert r == False
