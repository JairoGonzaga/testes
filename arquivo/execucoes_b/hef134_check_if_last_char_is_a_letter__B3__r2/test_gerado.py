"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef134_check_if_last_char_is_a_letter."""

import math

import pytest

from alvo import check_if_last_char_is_a_letter


def test_c1_r1():
    # [R1/normal] Última letra isolada como palavra separada por espaço (caso True básico)
    r = check_if_last_char_is_a_letter('apple pi e')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] Última letra é palavra isolada em frase curta
    r = check_if_last_char_is_a_letter('a b c d')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Última caractere é letra que faz parte de palavra (False)
    r = check_if_last_char_is_a_letter('apple pie')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Palavra de uma única letra como string inteira (letra isolada, True)
    r = check_if_last_char_is_a_letter('a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Última palavra com várias letras (False)
    r = check_if_last_char_is_a_letter('ab cd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Letra isolada após múltiplos espaços anteriores
    r = check_if_last_char_is_a_letter('x  y')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Letra maiúscula isolada como última palavra
    r = check_if_last_char_is_a_letter('abc Z')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Palavra de duas letras no final (False)
    r = check_if_last_char_is_a_letter('hi ok')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Último caractere é espaço após letra isolada (False)
    r = check_if_last_char_is_a_letter('apple pi e ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Último caractere é espaço após palavra (False)
    r = check_if_last_char_is_a_letter('abc ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] String com apenas um espaço (último caractere não é letra, False)
    r = check_if_last_char_is_a_letter(' ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Letra isolada precedida de espaço inicial (True)
    r = check_if_last_char_is_a_letter(' a')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Último caractere é dígito isolado (não alfabético, False)
    r = check_if_last_char_is_a_letter('abc 1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Último caractere é pontuação isolada (não alfabético, False)
    r = check_if_last_char_is_a_letter('abc .')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Letra isolada seguida de dígito, dígito é o último (False)
    r = check_if_last_char_is_a_letter('a 1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Letra colada a dígito no final, sem espaço (False)
    r = check_if_last_char_is_a_letter('a1')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Letra colada a pontuação no final, sem espaço (False)
    r = check_if_last_char_is_a_letter('b.')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/invalida] String vazia (False, conforme exemplo da especificação)
    r = check_if_last_char_is_a_letter('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] Apenas espaços múltiplos (último caractere não é letra, False)
    r = check_if_last_char_is_a_letter('   ')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Letra isolada com espaço no meio de texto maior (True)
    r = check_if_last_char_is_a_letter('the cat is a b')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Letra isolada após palavra longa, sem espaço final (True)
    r = check_if_last_char_is_a_letter('hello z')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/fronteira] Caractere especial acentuado como última letra isolada (letra alfabética isolada, True)
    r = check_if_last_char_is_a_letter('oi ç')
    assert type(r).__name__ == 'bool'
    assert r == True
