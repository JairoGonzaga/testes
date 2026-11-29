"""Testes gerados pela condição B (agente) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Palavra com mais caracteres únicos ("string" tem 6 únicos, os demais menos) deve ser retornada
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate entre "name" e "enam" (4 caracteres únicos cada) e "game" (4 únicos): deve retornar "enam", que vem primeiro em ordem lexicográfica
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com caracteres repetidos ("aaaaaaa", 1 caractere único) não vence palavras com mais caracteres únicos ("bb" e "cc" têm 1 cada, empate; a regra de desempate lexicográfico escolhe "aaaaaaa")
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'aaaaaaa'


def test_c4_r1():
    # [R1/fronteira] Lista com um único elemento deve retornar esse elemento
    assert find_max(['abc']) == 'abc'


def test_c5_r1():
    # [R1/normal] Empate no número de caracteres únicos com desempate lexicográfico: 'bca' e 'abc' têm 3 únicos cada; deve retornar 'abc'
    assert find_max(['bca', 'abc']) == 'abc'


def test_c6_r1():
    # [R1/fronteira] Palavra com um único caractere distinto repetido vs. palavra com dois caracteres distintos: a de maior número de únicos vence independentemente da ordem na lista
    assert find_max(['zzzz', 'ab']) == 'ab'


def test_c7_r1():
    # [R1/fronteira] Lista vazia não é definida pela regra; não há caso a testar
    assert find_max([]) == ''
