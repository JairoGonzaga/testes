"""Testes gerados pela condição B (agente) para hef014_all_prefixes."""

import math

import pytest

from alvo import all_prefixes


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: prefixos de 'abc' do menor para o maior
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_c2_r1():
    # [R1/fronteira] String vazia não tem prefixos não vazios; resultado deve ser lista vazia
    assert all_prefixes('') == []


def test_c3_r1():
    # [R1/fronteira] String de um único caractere retorna lista com apenas esse caractere
    assert all_prefixes('x') == ['x']


def test_c4_r1():
    # [R1/normal] Prefixos de uma string com dois caracteres, na ordem do menor para o maior
    assert all_prefixes('ab') == ['a', 'ab']


def test_c5_r1():
    # [R1/normal] Prefixos de uma string com caracteres repetidos mantêm a ordem por comprimento
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_c6_r1():
    # [R1/normal] Prefixos respeitam espaços e caracteres não alfabéticos como caracteres comuns
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_c7_r1():
    # [R1/normal] Cada elemento do retorno é prefixo da string de entrada e o último elemento é a própria string
    assert all_prefixes('hello') == ['h', 'he', 'hel', 'hell', 'hello']
