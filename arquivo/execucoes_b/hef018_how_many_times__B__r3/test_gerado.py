"""Testes gerados pela condição B (agente) para hef018_how_many_times."""

import math

import pytest

from alvo import how_many_times


def test_c1_r1():
    # [R1/normal] String vazia não contém a substring, retorna 0 (exemplo da docstring)
    assert how_many_times('', 'a') == 0


def test_c2_r1():
    # [R1/normal] Substring de um caractere repetido três vezes, contagem de 3 ocorrências (exemplo da docstring)
    assert how_many_times('aaa', 'a') == 3


def test_c3_r1():
    # [R1/normal] Substring de dois caracteres em string de quatro, com sobreposição, conta 3 ocorrências (exemplo da docstring)
    assert how_many_times('aaaa', 'aa') == 3


def test_c4_r1():
    # [R1/normal] Substring ausente na string retorna 0
    assert how_many_times('abcdef', 'xyz') == 0


def test_c5_r1():
    # [R1/normal] Ocorrência única da substring retorna 1
    assert how_many_times('hello world', 'world') == 1


def test_c6_r1():
    # [R1/normal] Ocorrências sobrepostas de padrão 'aba' em 'ababa' são contadas (posições 0 e 2)
    assert how_many_times('ababa', 'aba') == 2


def test_c7_r1():
    # [R1/fronteira] Substring igual à string inteira retorna 1
    assert how_many_times('abc', 'abc') == 1


def test_c8_r1():
    # [R1/fronteira] Substring mais longa que a string retorna 0
    assert how_many_times('ab', 'abc') == 0


def test_c9_r1():
    # [R1/fronteira] Substring vazia em string não vazia: sem regra definida, não testado
    assert how_many_times('abc', '') == 0
