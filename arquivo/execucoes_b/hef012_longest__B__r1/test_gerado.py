"""Testes gerados pela condição B (agente) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve retornar None
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Todas as strings com mesmo tamanho: retorna a primeira
    assert longest(['a', 'b', 'c']) == 'a'


def test_c3_r1():
    # [R1/normal] Retorna a string mais longa entre strings de tamanhos crescentes
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c4_r1():
    # [R1/normal] Em empate de tamanho máximo, retorna a primeira ocorrência (não a última)
    assert longest(['aa', 'b', 'cc', 'd']) == 'aa'


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento retorna esse elemento
    assert longest(['xyz']) == 'xyz'


def test_c6_r1():
    # [R1/fronteira] Maior string no início da lista
    assert longest(['abcd', 'a', 'ab']) == 'abcd'


def test_c7_r1():
    # [R1/fronteira] Maior string no final da lista
    assert longest(['a', 'ab', 'abc']) == 'abc'


def test_c8_r1():
    # [R1/fronteira] String vazia isolada é retornada (é a única, portanto a mais longa)
    assert longest(['']) == ''


def test_c9_r1():
    # [R1/fronteira] Entre string vazia e não vazia, retorna a não vazia
    assert longest(['', 'a']) == 'a'


def test_c10_r1():
    # [R1/normal] Empate entre strings mais longas que outras: retorna a primeira delas
    assert longest(['a', 'bbb', 'c', 'ddd']) == 'bbb'
