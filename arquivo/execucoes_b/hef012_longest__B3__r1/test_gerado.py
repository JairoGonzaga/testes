"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/normal] Lista com strings de tamanhos distintos; deve retornar a mais longa (exemplo da docstring)
    r = longest(['a', 'bb', 'ccc'])
    assert type(r).__name__ == 'str'
    assert r == 'ccc'


def test_c2_r1():
    # [R1/normal] Todas as strings com o mesmo tamanho; deve retornar a primeira (exemplo da docstring)
    r = longest(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c3_r1():
    # [R1/normal] A string mais longa está no início da lista
    r = longest(['abcd', 'ab', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c4_r1():
    # [R1/normal] A string mais longa está no meio da lista
    r = longest(['a', 'abc', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c5_r1():
    # [R1/normal] A string mais longa está no fim da lista
    r = longest(['a', 'ab', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c6_r1():
    # [R1/normal] Duas strings de maior tamanho empatadas; deve retornar a primeira delas
    r = longest(['ab', 'xyz', 'cd', 'efg'])
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c7_r1():
    # [R1/normal] Empate entre as duas primeiras strings mais longas, com uma mais curta depois
    r = longest(['ab', 'cd', 'e'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c8_r1():
    # [R1/normal] Lista com um único elemento; deve retornar esse elemento
    r = longest(['xyz'])
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c9_r1():
    # [R1/normal] Lista com dois elementos de tamanhos diferentes
    r = longest(['a', 'bb'])
    assert type(r).__name__ == 'str'
    assert r == 'bb'


def test_c10_r1():
    # [R1/normal] Lista com dois elementos de mesmo tamanho; deve retornar o primeiro
    r = longest(['aa', 'bb'])
    assert type(r).__name__ == 'str'
    assert r == 'aa'


def test_c11_r1():
    # [R1/fronteira] Lista vazia; deve retornar None (limite inferior do tamanho da lista)
    r = longest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c12_r1():
    # [R1/fronteira] Lista com uma única string vazia; a string vazia é um elemento válido e deve ser retornada
    r = longest([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/fronteira] String vazia no início seguida de string não vazia; a não vazia é a mais longa
    r = longest(['', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c14_r1():
    # [R1/fronteira] Strings vazias e uma string não vazia no meio; deve retornar a não vazia
    r = longest(['', '', 'x', ''])
    assert type(r).__name__ == 'str'
    assert r == 'x'


def test_c15_r1():
    # [R1/fronteira] Todas as strings vazias; deve retornar a primeira (vazia)
    r = longest(['', '', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] Diferença de tamanho mínima de 1 caractere entre duas strings
    r = longest(['abc', 'abcd'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c17_r1():
    # [R1/normal] Strings com espaços e caracteres especiais, cujo tamanho decide o resultado
    r = longest(['a b', '!!!!', '  '])
    assert type(r).__name__ == 'str'
    assert r == '!!!!'


def test_c18_r1():
    # [R1/normal] Strings com caracteres acentuados; o tamanho é contado em caracteres
    r = longest(['ação', 'pé', 'café'])
    assert type(r).__name__ == 'str'
    assert r == 'ação'


def test_c19_r1():
    # [R1/normal] Strings repetidas idênticas; deve retornar a primeira ocorrência da mais longa
    r = longest(['xy', 'abc', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c20_r1():
    # [R1/normal] Várias strings de tamanhos crescentes e decrescentes misturados
    r = longest(['a', 'bbbb', 'cc', 'ddd', 'e'])
    assert type(r).__name__ == 'str'
    assert r == 'bbbb'


def test_c21_r1():
    # [R1/normal] Lista com muitas strings curtas e uma string bem mais longa no final
    r = longest(['a', 'b', 'c', 'd', 'e', 'f', 'ghijk'])
    assert type(r).__name__ == 'str'
    assert r == 'ghijk'


def test_c22_r1():
    # [R1/normal] Lista com todas as strings de tamanho um; deve retornar a primeira
    r = longest(['p', 'q', 'r'])
    assert type(r).__name__ == 'str'
    assert r == 'p'
