"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/normal] Lista com strings de tamanhos crescentes; deve retornar a mais longa
    r = longest(['a', 'bb', 'ccc'])
    assert type(r).__name__ == 'str'
    assert r == 'ccc'


def test_c2_r1():
    # [R1/normal] Lista com strings de mesmo tamanho; deve retornar a primeira
    r = longest(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c3_r1():
    # [R1/normal] A mais longa está no início da lista
    r = longest(['abc', 'a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c4_r1():
    # [R1/normal] A mais longa está no meio da lista
    r = longest(['a', 'abcd', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c5_r1():
    # [R1/normal] A mais longa está no fim da lista
    r = longest(['a', 'ab', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c6_r1():
    # [R1/normal] Empate entre duas strings mais longas; retorna a primeira delas
    r = longest(['x', 'yy', 'zz', 'w'])
    assert type(r).__name__ == 'str'
    assert r == 'yy'


def test_c7_r1():
    # [R1/normal] Lista com um único elemento; retorna esse elemento
    r = longest(['solo'])
    assert type(r).__name__ == 'str'
    assert r == 'solo'


def test_c8_r1():
    # [R1/normal] Strings de tamanhos variados em ordem decrescente
    r = longest(['abc', 'ab', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c9_r1():
    # [R1/normal] Todas as strings de mesmo tamanho com conteúdos diferentes; retorna a primeira
    r = longest(['cat', 'dog', 'owl'])
    assert type(r).__name__ == 'str'
    assert r == 'cat'


def test_c10_r1():
    # [R1/normal] Duas strings, a segunda mais longa
    r = longest(['ab', 'abc'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c11_r1():
    # [R1/normal] Duas strings, a primeira mais longa
    r = longest(['abc', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c12_r1():
    # [R1/normal] Strings com espaços; o tamanho conta os espaços
    r = longest(['a b', 'ab', 'a  '])
    assert type(r).__name__ == 'str'
    assert r == 'a b'


def test_c13_r1():
    # [R1/normal] Strings com caracteres repetidos; a mais longa é retornada
    r = longest(['aa', 'aaa', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'aaa'


def test_c14_r1():
    # [R1/fronteira] Lista vazia; deve retornar None
    r = longest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/fronteira] Lista com uma única string vazia; retorna a string vazia
    r = longest([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] String vazia seguida de string não vazia; retorna a não vazia
    r = longest(['', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c17_r1():
    # [R1/fronteira] String não vazia seguida de string vazia; retorna a não vazia
    r = longest(['a', ''])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c18_r1():
    # [R1/fronteira] Todas as strings vazias; retorna a primeira
    r = longest(['', '', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c19_r1():
    # [R1/fronteira] Duas strings de tamanho 1 (menor diferença possível); retorna a primeira
    r = longest(['p', 'q'])
    assert type(r).__name__ == 'str'
    assert r == 'p'


def test_c20_r1():
    # [R1/fronteira] Diferença de tamanho de exatamente 1 caractere
    r = longest(['ab', 'abc', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c21_r1():
    # [R1/fronteira] Empate de tamanho com a primeira string vazia e as demais de tamanho 1
    r = longest(['', 'a', 'b'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c22_r1():
    # [R1/normal] Lista com muitas strings curtas; a de maior tamanho aparece uma única vez
    r = longest(['a', 'b', 'cc', 'd', 'e'])
    assert type(r).__name__ == 'str'
    assert r == 'cc'


def test_c23_r1():
    # [R1/normal] Strings com caracteres não ASCII; o tamanho é em caracteres
    r = longest(['ção', 'ab', 'é'])
    assert type(r).__name__ == 'str'
    assert r == 'ção'


def test_c24_r1():
    # [R1/normal] Duas strings de mesmo tamanho nas extremidades; retorna a primeira
    r = longest(['abc', 'x', 'def'])
    assert type(r).__name__ == 'str'
    assert r == 'abc'
