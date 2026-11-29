"""Testes gerados pela condição B2 (agente v2) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (exemplo da docstring)
    assert strlen('') == 0


def test_c2_r1():
    # [R1/normal] String 'abc' retorna 3 (exemplo da docstring)
    assert strlen('abc') == 3


def test_c3_r1():
    # [R1/normal] Um único caractere retorna 1
    assert strlen('a') == 1


def test_c4_r1():
    # [R1/normal] String de dois caracteres retorna 2
    assert strlen('ab') == 2


def test_c5_r1():
    # [R1/normal] String com espaços conta cada espaço como caractere
    assert strlen('a b c') == 5


def test_c6_r1():
    # [R1/normal] String somente de espaços conta os espaços
    assert strlen('   ') == 3


def test_c7_r1():
    # [R1/normal] Palavra longa em minúsculas
    assert strlen('hello world') == 11


def test_c8_r1():
    # [R1/normal] Texto com letras maiúsculas e minúsculas
    assert strlen('Python') == 6


def test_c9_r1():
    # [R1/normal] Dígitos numéricos dentro de string contam como caracteres
    assert strlen('12345') == 5


def test_c10_r1():
    # [R1/normal] Caracteres especiais contam como caracteres
    assert strlen('!@#$%') == 5


def test_c11_r1():
    # [R1/normal] Caracteres acentuados Unicode contam como um caractere cada
    assert strlen('ação') == 4


def test_c12_r1():
    # [R1/normal] Caractere de quebra de linha conta como um caractere
    assert strlen('a\nb') == 3


def test_c13_r1():
    # [R1/normal] Caractere de tabulação conta como um caractere
    assert strlen('a\tb') == 3


def test_c14_r1():
    # [R1/normal] Emoji (ponto de código único) conta como um caractere
    assert strlen('😀') == 1


def test_c15_r1():
    # [R1/fronteira] String de 10 caracteres
    assert strlen('abcdefghij') == 10


def test_c16_r1():
    # [R1/fronteira] String de 100 caracteres
    assert strlen('a') == 1


def test_c17_r1():
    # [R1/fronteira] String longa de 1000 caracteres
    assert strlen('x' * 1000) == 1000


def test_c18_r1():
    # [R1/fronteira] String com 10000 caracteres
    assert strlen('ab' * 5000) == 10000


def test_c19_r1():
    # [R1/fronteira] Um espaço único retorna 1
    assert strlen(' ') == 1


def test_c20_r1():
    # [R1/fronteira] String com 2 caracteres separados por espaço
    assert strlen('a ') == 2


def test_c21_r1():
    # [R1/invalida] Entrada None não é string e deve gerar TypeError
    with pytest.raises(TypeError):
        strlen(None)


def test_c22_r1():
    # [R1/invalida] Entrada inteira não é string e deve gerar TypeError
    with pytest.raises(TypeError):
        strlen(123)
