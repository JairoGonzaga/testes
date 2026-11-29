"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia retorna 0
    r = strlen('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] String de três caracteres retorna 3
    r = strlen('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/normal] String de um único caractere retorna 1
    r = strlen('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] String de dois caracteres retorna 2
    r = strlen('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c5_r1():
    # [R1/normal] String com quatro caracteres retorna 4
    r = strlen('abcd')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c6_r1():
    # [R1/normal] String com espaços conta cada espaço como caractere
    r = strlen('a b c')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c7_r1():
    # [R1/normal] String apenas com espaços conta os espaços
    r = strlen('   ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] String com dígitos numéricos como texto
    r = strlen('12345')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] String com caracteres especiais
    r = strlen('a!@#')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c10_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas
    r = strlen('AbC')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c11_r1():
    # [R1/normal] String com acentuação conta caracteres Unicode individuais
    r = strlen('ação')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c12_r1():
    # [R1/normal] String com quebra de linha conta o caractere de nova linha
    r = strlen('a\nb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/normal] String com tabulação conta o caractere de tab
    r = strlen('a\tb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] String com dez caracteres
    r = strlen('abcdefghij')
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c15_r1():
    # [R1/normal] String com emoji de um codepoint conta como um caractere
    r = strlen('a😀b')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/fronteira] Fronteira: string de um caractere (menor não vazia)
    r = strlen('x')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c18_r1():
    # [R1/fronteira] Fronteira: string apenas com espaço único
    r = strlen(' ')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/fronteira] Fronteira: string com dois espaços consecutivos
    r = strlen('  ')
    assert type(r).__name__ == 'int'
    assert r == 2
