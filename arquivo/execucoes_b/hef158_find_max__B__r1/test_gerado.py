"""Testes gerados pela condição B (agente) para hef158_find_max."""

import math

import pytest

from alvo import find_max


def test_c1_r1():
    # [R1/normal] Palavra com mais caracteres únicos (string, 6) vence as demais da lista
    assert find_max(['name', 'of', 'string']) == 'string'


def test_c2_r1():
    # [R1/normal] Empate em caracteres únicos (name e enam, ambas com 4): retorna a que vem primeiro lexicograficamente ('enam')
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_c3_r1():
    # [R1/normal] Palavra com repetições (aaaaaaa, 1 caractere único) não vence palavras com mais caracteres únicos (bb e cc também têm 1, mas aaaaaaa é 'primeira' lexicograficamente entre os de maior contagem apenas s
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'aaaaaaa'


def test_c4_r1():
    # [R1/normal] Lista com uma única palavra retorna essa palavra
    assert find_max(['abc']) == 'abc'


def test_c5_r1():
    # [R1/normal] Desempate lexicográfico entre palavras com mesma quantidade de caracteres únicos, independente da ordem na lista
    assert find_max(['zyx', 'abc', 'mno']) == 'abc'


def test_c6_r1():
    # [R1/fronteira] Palavras que diferem apenas por repetição: 'abcabc' tem 3 únicos, 'abcd' tem 4 — vence 'abcd'
    assert find_max(['abcabc', 'abcd']) == 'abcd'


def test_c7_r1():
    # [R1/fronteira] Lista vazia: nenhuma palavra disponível para retornar
    assert find_max([]) == ''
