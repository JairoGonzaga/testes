"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/normal] Lista com strings de comprimentos crescentes; deve retornar a mais longa
    r = longest(['a', 'bb', 'ccc'])
    assert type(r).__name__ == 'str'
    assert r == 'ccc'


def test_c2_r1():
    # [R1/normal] Lista com strings de mesmo comprimento; deve retornar a primeira
    r = longest(['a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c3_r1():
    # [R1/normal] Lista vazia; deve retornar None
    r = longest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c4_r1():
    # [R1/normal] Lista com um único elemento; deve retornar esse elemento
    r = longest(['xyz'])
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c5_r1():
    # [R1/normal] A string mais longa está no meio da lista
    r = longest(['a', 'bbb', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'bbb'


def test_c6_r1():
    # [R1/normal] A string mais longa está no início da lista
    r = longest(['aaaa', 'b', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'aaaa'


def test_c7_r1():
    # [R1/normal] A string mais longa está no fim da lista
    r = longest(['a', 'b', 'ccc'])
    assert type(r).__name__ == 'str'
    assert r == 'ccc'


def test_c8_r1():
    # [R1/normal] Duas strings de maior comprimento empatadas; deve retornar a primeira delas
    r = longest(['a', 'bbb', 'ccc', 'd'])
    assert type(r).__name__ == 'str'
    assert r == 'bbb'


def test_c9_r1():
    # [R1/normal] Empate entre a primeira e a última de maior comprimento, com menores no meio
    r = longest(['aa', 'b', 'cc'])
    assert type(r).__name__ == 'str'
    assert r == 'aa'


def test_c10_r1():
    # [R1/normal] Todas as strings de comprimento igual com conteúdo distinto; retorna a primeira
    r = longest(['xy', 'zw', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'xy'


def test_c11_r1():
    # [R1/fronteira] Lista com duas strings, uma mais longa que a outra
    r = longest(['a', 'bb'])
    assert type(r).__name__ == 'str'
    assert r == 'bb'


def test_c12_r1():
    # [R1/fronteira] Lista com duas strings de mesmo comprimento; retorna a primeira
    r = longest(['ab', 'cd'])
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c13_r1():
    # [R1/fronteira] Strings vazias com uma string não vazia; retorna a não vazia
    r = longest(['', '', 'a'])
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c14_r1():
    # [R1/fronteira] Todas as strings vazias; empate total, retorna a primeira
    r = longest(['', ''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c15_r1():
    # [R1/fronteira] Lista com uma única string vazia; retorna essa string vazia (não None)
    r = longest([''])
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] Strings com um caractere de diferença de tamanho no início e no fim
    r = longest(['abc', 'ab', 'abcd'])
    assert type(r).__name__ == 'str'
    assert r == 'abcd'


def test_c17_r1():
    # [R1/normal] Strings com espaços: o espaço conta como caractere para o comprimento
    r = longest(['a b c', 'ab'])
    assert type(r).__name__ == 'str'
    assert r == 'a b c'


def test_c18_r1():
    # [R1/normal] Strings com caracteres repetidos de comprimentos diferentes
    r = longest(['aaa', 'aaaa', 'aa'])
    assert type(r).__name__ == 'str'
    assert r == 'aaaa'


def test_c19_r1():
    # [R1/normal] Lista com muitas strings de tamanhos variados e o maior no meio
    r = longest(['a', 'bb', 'ccccc', 'dd', 'eee', 'f'])
    assert type(r).__name__ == 'str'
    assert r == 'ccccc'


def test_c20_r1():
    # [R1/normal] Strings com símbolos e dígitos; a mais longa deve ser retornada
    r = longest(['1', '#$%', 'ab2'])
    assert type(r).__name__ == 'str'
    assert r == '#$%'


def test_c21_r1():
    # [R1/fronteira] Lista de três strings de comprimento 1; retorna a primeira
    r = longest(['x', 'y', 'z'])
    assert type(r).__name__ == 'str'
    assert r == 'x'


def test_c22_r1():
    # [R1/invalida] Entrada None no lugar da lista; regra não define comportamento, mas a assinatura exige List[str]
    r = longest(None)
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c23_r1():
    # [R1/normal] Strings com case diferente de mesmo comprimento; retorna a primeira
    r = longest(['AB', 'ab', 'Ab'])
    assert type(r).__name__ == 'str'
    assert r == 'AB'


def test_c24_r1():
    # [R1/normal] Lista com string longa seguida de várias curtas; retorna a longa
    r = longest(['abcdef', 'a', 'b', 'c'])
    assert type(r).__name__ == 'str'
    assert r == 'abcdef'
