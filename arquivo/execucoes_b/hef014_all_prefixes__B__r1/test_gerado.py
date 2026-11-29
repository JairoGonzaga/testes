"""Testes gerados pela condição B (agente) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor para o maior
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/fronteira] String vazia não possui prefixos não vazios; retorna lista vazia
    assert all_prefixes('') == []


def test_c3_r1():
    # [R1/fronteira] String com um único caractere retorna apenas ele mesmo
    assert all_prefixes('x') == ['x']


def test_c4_r1():
    # [R1/normal] Prefixos de string com dois caracteres, ordenados do menor para o maior
    assert all_prefixes('ab') == ['a', 'ab']


def test_c5_r1():
    # [R1/normal] Prefixos de string com caracteres repetidos mantêm a ordem por comprimento
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c6_r1():
    # [R1/normal] Prefixos de string com espaços são preservados, incluindo o espaço
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c7_r1():
    # [R1/normal] Prefixos de string com caracteres não ASCII (acentuados)
    assert all_prefixes('áb') == ['á', 'áb']


def test_c8_r1():
    # [R1/normal] Número de prefixos retornados é igual ao comprimento da string de entrada
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']
