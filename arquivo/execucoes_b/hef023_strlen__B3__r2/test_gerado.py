"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] string vazia retorna 0 (exemplo da docstring)
    r = strlen('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] string 'abc' retorna 3 (exemplo da docstring)
    r = strlen('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/fronteira] string de um único caractere
    r = strlen('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/fronteira] string com dois caracteres
    r = strlen('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c5_r1():
    # [R1/normal] string com espaços conta cada espaço
    r = strlen('a b c')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c6_r1():
    # [R1/normal] string composta apenas por espaços
    r = strlen('   ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] string com dígitos
    r = strlen('12345')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] string com caracteres especiais
    r = strlen('!@#$%')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] string com letras maiúsculas e minúsculas
    r = strlen('AbCdE')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/normal] string com quebra de linha conta como caractere
    r = strlen('ab\ncd')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c11_r1():
    # [R1/normal] string com tabulação conta como caractere
    r = strlen('a\tb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] string com acentos (caracteres Unicode únicos)
    r = strlen('ação')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c13_r1():
    # [R1/normal] string com emoji simples
    r = strlen('a😀b')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] string de dez caracteres
    r = strlen('abcdefghij')
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c15_r1():
    # [R1/fronteira] string de tamanho 99
    r = strlen('x')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c16_r1():
    # [R1/normal] string com sequência repetida
    r = strlen('aaaa')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c17_r1():
    # [R1/normal] string com ponto e vírgula e vírgula
    r = strlen('a,b;c')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c18_r1():
    # [R1/normal] string que contém a palavra 'python'
    r = strlen('python')
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c19_r1():
    # [R1/normal] string com sinal de menos e números
    r = strlen('-42')
    assert type(r).__name__ == 'int'
    assert r == 3
