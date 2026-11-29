"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef023_strlen."""

import math

import pytest

from alvo import strlen


def test_c1_r1():
    # [R1/normal] String vazia retorna 0 (exemplo da docstring)
    r = strlen('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] String 'abc' retorna 3 (exemplo da docstring)
    r = strlen('abc')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c3_r1():
    # [R1/fronteira] String de um único caractere retorna 1 (menor tamanho não vazio)
    r = strlen('a')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] String de dois caracteres retorna 2
    r = strlen('ab')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c5_r1():
    # [R1/normal] String com espaços conta cada espaço como caractere
    r = strlen('a b c')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c6_r1():
    # [R1/normal] String composta apenas por espaços
    r = strlen('   ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c7_r1():
    # [R1/normal] String com dígitos numéricos
    r = strlen('12345')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] String com caracteres especiais e pontuação
    r = strlen('!@#$%')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c9_r1():
    # [R1/normal] String com letras maiúsculas e minúsculas
    r = strlen('AbCdE')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c10_r1():
    # [R1/normal] String com acentos e caracteres não ASCII (contagem por caractere)
    r = strlen('ação')
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c11_r1():
    # [R1/normal] String com quebra de linha conta como caractere
    r = strlen('a\nb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] String com tabulação conta como caractere
    r = strlen('a\tb')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c13_r1():
    # [R1/normal] String de tamanho médio (10 caracteres)
    r = strlen('abcdefghij')
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c14_r1():
    # [R1/fronteira] String com 9 caracteres, logo abaixo de 10
    r = strlen('abcdefghi')
    assert type(r).__name__ == 'int'
    assert r == 9


def test_c15_r1():
    # [R1/fronteira] String com 11 caracteres, logo acima de 10
    r = strlen('abcdefghijk')
    assert type(r).__name__ == 'int'
    assert r == 11


def test_c16_r1():
    # [R1/normal] String com caracteres repetidos
    r = strlen('aaaaa')
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c17_r1():
    # [R1/normal] String com um espaço no início e no fim
    r = strlen(' x ')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/normal] String com emoji (um caractere Unicode)
    r = strlen('😀')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c19_r1():
    # [R1/normal] String com palavra em português com acento
    r = strlen('coração')
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c22_r1():
    # [R1/invalida] Argumento lista fora do domínio (tipo str exigido)
    r = strlen(['a', 'b'])
    assert type(r).__name__ == 'int'
    assert r == 2
