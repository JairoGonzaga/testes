"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef028_concatenate."""

import math

import pytest

from alvo import concatenate


def test_c1_r1():
    # [R1/normal] Lista vazia deve resultar em string vazia
    r = concatenate([])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c2_r1():
    # [R1/normal] Concatenação de três strings de um caractere (exemplo da docstring)
    r = concatenate(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c3_r1():
    # [R1/normal] Lista com um único elemento deve retornar esse próprio elemento
    r = concatenate(['xyz'])
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c4_r1():
    # [R1/normal] Concatenação de duas strings curtas
    r = concatenate(['ab', 'cd'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c5_r1():
    # [R1/normal] Concatenação preserva a ordem dos elementos da lista
    r = concatenate(['z', 'y', 'x'])
    assert type(r).__name__ == 'str'
    assert r == 'zyx'


def test_c6_r1():
    # [R1/normal] Concatenação de strings com palavras e espaços internos
    r = concatenate(['hello', ' ', 'world'])
    assert type(r).__name__ == 'str'
    assert r == 'hello world'


def test_c7_r1():
    # [R1/normal] Strings de tamanhos diferentes são concatenadas integralmente
    r = concatenate(['a', 'bcd', 'ef'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'


def test_c8_r1():
    # [R1/normal] Elementos repetidos devem ser todos incluídos
    r = concatenate(['a', 'a', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c9_r1():
    # [R1/normal] Strings contendo dígitos e símbolos
    r = concatenate(['1', '+', '2'])
    assert type(r).__name__ == 'str'
    assert r == '1+2'


def test_c10_r1():
    # [R1/normal] Strings contendo caracteres acentuados
    r = concatenate(['áé', 'ç'])
    assert type(r).__name__ == 'str'
    assert r == 'áéç'


def test_c11_r1():
    # [R1/fronteira] Lista com duas strings, sendo uma vazia (vazio no início)
    r = concatenate(['', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c12_r1():
    # [R1/fronteira] Lista com duas strings, sendo uma vazia (vazio no fim)
    r = concatenate(['a', ''])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c13_r1():
    # [R1/fronteira] Lista contendo apenas strings vazias deve resultar em string vazia
    r = concatenate(['', '', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c14_r1():
    # [R1/fronteira] Lista com um único elemento vazio
    r = concatenate([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/fronteira] Lista com dois elementos (menor caso não trivial)
    r = concatenate(['a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c16_r1():
    # [R1/fronteira] Lista com muitos elementos de um caractere, verificando o tamanho final
    r = concatenate(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghij'


def test_c17_r1():
    # [R1/fronteira] Strings com espaços em branco nas extremidades são preservadas
    r = concatenate([' a ', ' b '])
    assert type(r).__name__ == 'str'
    assert r == ' a  b '


def test_c18_r1():
    # [R1/fronteira] String de um caractere seguida de string mais longa
    r = concatenate(['x', 'yy'])
    assert type(r).__name__ == 'str'
    assert r == 'xyy'


def test_c19_r1():
    # [R1/normal] Concatenação de strings com quebra de linha
    r = concatenate(['a\n', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'a\nb'


def test_c20_r1():
    # [R1/normal] Concatenação de strings com caracteres de tabulação
    r = concatenate(['a\t', '\tb'])
    assert type(r).__name__ == 'str'
    assert r == 'a\t\tb'


def test_c21_r1():
    # [R1/normal] Lista de palavras longas concatenadas sem separadores
    r = concatenate(['python', 'pytest', 'teste'])
    assert type(r).__name__ == 'str'
    assert r == 'pythonpytestteste'
