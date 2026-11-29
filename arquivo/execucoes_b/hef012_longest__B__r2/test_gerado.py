"""Testes gerados pela condição B (agente) para hef012_longest."""

import math

import pytest

from alvo import longest


def test_c1_r1():
    # [R1/fronteira] Lista vazia deve retornar None
    assert longest([]) == None


def test_c2_r1():
    # [R1/normal] Strings de mesmo tamanho: retorna a primeira ocorrência
    assert longest(['a', 'b', 'c']) == 'a'


def test_c3_r1():
    # [R1/normal] Retorna a string mais longa entre strings de tamanhos crescentes
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_c4_r1():
    # [R1/normal] Em caso de empate no tamanho máximo, retorna a primeira ocorrência (a mais longa aparece no meio)
    assert longest(['a', 'bbb', 'cc', 'ddd']) == 'bbb'


def test_c5_r1():
    # [R1/fronteira] Lista com um único elemento retorna esse elemento
    assert longest(['xyz']) == 'xyz'


def test_c6_r1():
    # [R1/fronteira] Lista com uma string vazia retorna a string vazia (é a única e portanto a mais longa)
    assert longest(['']) == ''


def test_c7_r1():
    # [R1/fronteira] String vazia seguida de string não vazia retorna a não vazia
    assert longest(['', 'a']) == 'a'


def test_c8_r1():
    # [R1/fronteira] Strings vazias em empate retornam a primeira
    assert longest(['', '']) == ''
